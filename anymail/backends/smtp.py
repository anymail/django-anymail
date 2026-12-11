from email.policy import SMTP
from smtplib import SMTPRecipientsRefused

import django
from django.core.mail.backends.smtp import EmailBackend as SMTPEmailBackend

from ..exceptions import AnymailAPIError
from ..message import AnymailRecipientStatus
from ..utils import parse_single_address
from .base import AnymailBaseBackend, BasePayload


class EmailBackend(AnymailBaseBackend, SMTPEmailBackend):
    """Send email through an SMTP server, with Anymail signals and status."""

    esp_name = "SMTP"

    def open(self):
        return SMTPEmailBackend.open(self)

    def close(self):
        SMTPEmailBackend.close(self)

    def send_messages(self, email_messages):
        # Bridge Django's SMTP connection lifecycle (lock, open, silent
        # failures) with Anymail's _send loop (payloads, status, signals).
        # super() is AnymailBaseBackend.send_messages, not Django's.
        if email_messages:
            with self._lock:
                if (connection_created := self.open()) is not None and self.connection:
                    try:
                        return super().send_messages(email_messages)
                    finally:
                        if connection_created:
                            self.close()
        return 0

    def build_message_payload(self, message, defaults):
        return SMTPPayload(message, defaults, self)

    def post_to_esp(self, payload, message):
        from_email = (
            payload.envelope_sender or parse_single_address(message.from_email)
        ).format_addr_spec(idna_encode=self.idna_encode)
        recipients = [
            recipient.format_addr_spec(idna_encode=self.idna_encode)
            for recipient in payload.recipients
        ]
        mime_message = message.message()
        as_bytes_kwargs = {"policy": SMTP}
        if django.VERSION < (6, 0):
            as_bytes_kwargs = {"linesep": "\r\n"}
        mime_bytes = mime_message.as_bytes(**as_bytes_kwargs)
        try:
            refused = self.connection.sendmail(from_email, recipients, mime_bytes)
        except SMTPRecipientsRefused as err:
            refused = err.recipients
        except OSError as err:
            raise AnymailAPIError(
                "Error sending message through SMTP",
                email_message=message,
                payload=payload,
                backend=self,
            ) from err
        return mime_message["Message-ID"], refused

    def parse_recipient_status(self, response, payload, message):
        message_id, refused = response
        return {
            recipient.addr_spec: (
                AnymailRecipientStatus(message_id=None, status="rejected")
                if recipient.format_addr_spec(idna_encode=self.idna_encode) in refused
                else AnymailRecipientStatus(message_id=message_id, status="queued")
            )
            for recipient in payload.recipients
        }


class SMTPPayload(BasePayload):
    def init_payload(self):
        self.recipients = []
        self.envelope_sender = None

    def _no_send_defaults(self, attr):
        # Standard EmailMessage attrs are serialized by EmailMessage.message().
        # The merged default cannot be forced back into the message.
        if attr in self.defaults:
            self.unsupported_feature(f"Anymail send defaults for '{attr}'")

    def set_from_email(self, email):
        self._no_send_defaults("from_email")

    def set_recipients(self, recipient_type, emails):
        self.recipients += emails
        self._no_send_defaults(recipient_type)

    def set_subject(self, subject):
        self._no_send_defaults("subject")

    def set_reply_to(self, emails):
        self._no_send_defaults("reply_to")

    def set_extra_headers(self, headers):
        self._no_send_defaults("extra_headers")

    def set_text_body(self, body):
        self._no_send_defaults("body")

    def set_html_body(self, body):
        self._no_send_defaults("body")

    def set_alternatives(self, alternatives):
        self._no_send_defaults("alternatives")

    def set_attachments(self, attachments):
        self._no_send_defaults("attachments")

    def set_envelope_sender(self, email):
        self.envelope_sender = email
