# AI Contribution Policy

Anymail is maintained by a community of volunteers, many of whom rely on it in production. We depend on contributors who have a vested interest in keeping the project sustainable, who discuss before they code, learn how everything fits together, and who ultimately stick around to grow our community.

AI can genuinely help with contributing—for exploring an unfamiliar part of the code, thinking through a problem, or keeping track of a complex review. But AI also makes it cheap to generate plausible-looking contributions, which can overwhelm maintainers and threaten the project's health. This policy aims to welcome the first kind of AI use while protecting the project from the second.

Our basic policy is simple: Every contribution must be backed by a **human** who **understands** and takes **responsibility** for it. This includes PRs, issues, discussions, comments, code reviews, responses to feedback, and all other forms of contribution.

> [!IMPORTANT]
> Use AI to help _build_ your understanding, not to _avoid_ the effort of understanding.
>
> Using AI to generate code or text you don't understand is not a shortcut; it shifts work onto reviewers and maintainers without adding value. And you cannot truly take responsibility for your contribution if you don't understand it.
>
> If this approach doesn't fit how you want to work, Anymail probably isn't the right project for you to contribute to.

## What we expect from you

As a contributor, you are expected to:

- **Act and speak for yourself.** You, the human, are the essential component in a healthy contributor community. Your contributions should reflect your own thoughts and intent.
  - Summarize your own understanding of AI commentary. Don't post generic or irrelevant material (such as the AI's status reports on its actions).
  - Do not just copy and paste AI-generated content. (When maintainers want to chat with an AI, they can use their own. A high-latency conversation with _your_ AI—relayed through you—is both inefficient and unhelpful.)
  - _Never_ allow an AI to post content directly to this project on your behalf. Agentic tools must not submit content through APIs or MCPs. Do not trigger AI review or quality bots in this repository.
  - Using AI-assisted translation is fine, but compose your own thoughts first (in your preferred language) and then translate them.

- **Understand what you are submitting.** You, the human, are ultimately responsible for your contribution. You must understand it and be happy with its quality.
  - Carefully review all AI-generated material. Independently verify its accuracy with reliable sources.
  - Before you submit code, make sure you (not just the AI) can explain what your proposed changes do and why they are correct.
  - Leverage your understanding when you engage in discussion about the contribution. (Replying to questions with AI responses is not only unhelpful, as noted above, but it also doesn't demonstrate understanding.)

- **Disclose AI use explicitly.** Be transparent when you are working with an AI.
  - If AI tools contributed meaningfully to your contribution, say so. (A few lines of autocompletion don't need disclosure _if_ they reflect what you would have written on your own. Anything more does. When in doubt, disclose.)
  - Identify the AI, summarize how you used it, and explain how you (the human) have verified its work. Include this "AI disclosure" in the discussion (issue, PR summary, review comment, etc.).
  - Do not list an AI as `Co-authored-by:` in a commit message. If your tool adds this, remove it. As noted below, the project can only accept code from human authors who are responsible for the content and have the legal right to submit it.

- **Have the legal right to submit the contribution.** You, the human, are responsible for the legality of your contribution. Using an AI does not change that.
  - You must be the author and owner of the contribution, or otherwise have the legal right to submit it for use under the project's license.
  - This licensing requirement is the norm for open source projects, even when AI isn't involved. It's also a specific term you (the human) agreed to in [GitHub's Terms of Service][inbound-outbound].

## What you can expect from us

- Maintainers, reviewers, and other contributors will hold themselves to these same standards.

- Contributions that do not follow this policy may be rejected, closed, hidden, or reported to GitHub as appropriate. Serious or repeated violations may result in blocking the contributor's account from the project.

- Maintainers may decline or deprioritize any contribution—even a correct, fully disclosed one—if they determine the cost of reviewing and maintaining it outweighs its value to the project. Please understand that maintainer time is the project's scarcest resource; if this occurs, it isn't a judgment of you.

---

## Credits

Some parts of this policy are inspired by or adapted from:

- The [Open edX _AI Contribution Policy_][openedx-ai-policy].
- The [RealOrangeOne _Generative AI / LLM Policy_][realorangeone-ai-policy], which is itself based on the [attrs _Generative AI / LLM Policy_][attrs-ai-policy].

[attrs-ai-policy]: https://github.com/python-attrs/attrs/blob/main/.github/AI_POLICY.md
[inbound-outbound]: https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#6-contributions-under-repository-license
[openedx-ai-policy]: https://github.com/openedx/.github/blob/master/AI_POLICY.md
[realorangeone-ai-policy]: https://github.com/RealOrangeOne/RealOrangeOne/blob/master/AI_POLICY.md
