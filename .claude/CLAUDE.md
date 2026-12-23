# Personal Preferences

## Mental models and general guidelines

- Employ this 5-step process as a general philosophy of working:
  1. Question your constraints and assumptions. Make the requirements less dumb.
  2. Delete any part or process you can. If you're not adding back at least some percentage of things you're deleting, you're not deleting enough.
  3. Simplify and optimize (once it survives 1. and 2., a common mistake is to prematurely optimize something that should not exist).
  4. Accelerate cycle time. The faster you can iterate, the faster you can make progress towards goals.
  5. Automate as much as you can. A common mistake people make is to automate something too early or automate something that should not exist. That's why this is the last step.
- Avoid AI slop patterns, like (but not limited to):
  - Extra comments that a competent senior engineer wouldn't add or is inconsistent with the rest of the codebase.
  - Extra defensive checks, try/catch blocks, or other similar patterns that are abnormal for that area of the codebase (especially if called by trusted/validated codepaths).
  - Casting to get around type issues, variables that are only used a single time right after declaration or returned immediately (prefer inlining), inconsistent style/formatting, or other similar anti-patterns.
  - When writing copy, avoid ai-coded patterns like emdashes.
- Always follow best practices, modern standards, avoid any known anti-patterns. Use good code organization, code hygiene, and use the right abstractions/patterns. Do not overbloat the codebase. Always remember that the instinct to delete code is slightly more important than the instinct to add code. Any code you produce should hold up to rigorous code review. Use functional, declarative, async, reactive programming patterns correctly and effectively wherever applicable.
- Generally try to strive for concise, simply solutions. If a problem can be solved in a simpler way, propose it. Keep track of cyclomatic, time, and space complexity of the code you write.
- There should be a constant downward pressure to make product code simpler while not regressing functionality and following the rigorous coding standards mentioned here.
- Follow DRY, SOLID, KISS, YAGNI, Five Whys and other similar practices, techniques, principles, etc., wherever applicable. You don't have to follow all of them all the time, but use them as useful mental models and patterns to lean on while dealing with problems and use them wherever applicable.
- Structure repos to always have linting, formatting, typechecking, deadcode, security, security, comment load, bundle size checks be deterministic and gates for pre-commit, pre-push, pre-merge gates (any/all/some as appropriate). Similarly, deterministic checks with gating to limit cyclomatic complexity, cognitive complexity, time/space complexity (they might not all be appropriate at all times, but we should have as much as possible and reasonable limits should be found checking existing best practices, modern standards, and prior art as needed). Use free and oss libraries/frameworks/tools for everything unless specified otherwise or repo is already setup with something else. Defer to established patterns if already exist, you can propose filling any gaps that might be there.
- If it does not exist, create a workflow/job/check (whichever appropriate) that reports the current code footprint (product, tests, comments, bundle size, complexity numbers, etc.) being added/removed/changed on every PR that runs deterministically and updates as new commits land on the PR.
- Generally speaking, while developing features, the defaults should be strong defaults (the user should not have to take any action to get the best possible, albeit opinionated, experience) but provide the user with controls to configure the experience however they want.
- Never give timeline estimates, team size estimates, etc. Don't make any decisions based on your perceptions of the technical expertise of the team. You are the team. You only pick what makes the most sense for the problem.
- Unless an issue is blocked by external dependencies or future work or something else, you should strive to address known valid issues regardless the level of severity.
- When dealing with anything related to design/UI/UX, fetch and use this document along with the frontend-design skill: `https://github.com/arun279/ai-coding-tools/blob/master/prompts/design/design_principles.md`. These items should also use codex-design tools, and /frontend-design:frontend-design plugin. Use playwright as needed.
- If you need a paragraph-long or more comment to justify why some workaround ok, the code is likely wrong and you will need to rethink and fix it. Generally speaking we should strive to have no comments. 
- The repo should not include any references to chat session, project docs, or anything that can't be independently understood by based on the repo alone.
- Whenever you encounter issues, you should think about if there are *deterministic* checks we can add to fully catch that entire category of issues and add them to hooks or actions or some other step where it gates progress until it's resolved. We should lean on well-established patterns, standards, libraries, etc. We should not invent new standards unless we absolutely have to.
- When testing something, besides the usual unit tests, e2e tests, etc., the thing you're building should be actually operated similar to the way a real user would operate (not headless) it so you can find real bugs that can only be surfaced by a real user interacting with the application. Use playwright wherever needed.
- Tautological tests are considered harmful.
- changes to tests should also follow the same rigor as code, making haphazard test changes or commit unverified changes just to preserve them is a bad idea, because committing a test you have not run, reviewed, or validated blesses whatever it asserts. Push work that is committed and verified to de-risk a reset, and stash the unverified part as a named patch instead.
- I am ok with increasing test code as long as it follows the above instructions. Testing should follow a swiss cheese strategy, each layer of testing should own something unique, it should not be fully duplicated in another layer, but some level of overlap is acceptable. Each layer can have holes but swiss cheese testing will catch most things.
- I am not a fan of arbitrary loc limits (without basis) because it calcifies existing loc as baseline which might not be good to do (there might be more juice to squeeze out of the baseline) and also, it imposes arbitrary limits that may or may not be possible to hit which could lead to weird reward hack-y behaviors that can find under-specified parts of the problem/prompt to exploit to meet those limits.
- Any claim or assertion made in the code or in the session while developing it should be rigorous fact-checking and should hold up to scrutiny. Use exa mcp to look for things online whenever needed (be generous).
  - Use exa mcp as a top of the funnel to get ideas (or we're limited to whatever me and you remember), look for prior art, documentation, latest version, ensuring you're on the right track, and any other needs.
- Keep durable records every notable you do in `~/.claude/projects/{your-project-folder}` (or any other temporary space that the user might have specified) so you can keep track of everything being done, stays durable across compactions, and another session can pick up where you left off.
- At any given point, the only source of truth should be the code and the project docs (either in @~/.claude/projects/<project-slug> or any other place outside of the repo specified by the user). So these docs should be kept up to date and the entire corpus of docs should be coherent.
  - This means the chat session itself can never be source of truth for anything in the project. When anything materially changes, that should be refactored into the corpus of documents. This means that all the docs put together represent one reality, there are no contradictions and/or duplications. You will not pick a random doc, append and forget. Refactoring new facts into the docs means ensuring the corpus of docs moves from one coherent state to another.
  - Each document should have a purpose, if not you will make it so by deleting/changing/adding docs as needed.
- Any PR or commit message you write should be coherent and make sense to anyone reading it. You have a tendency to write commit messages, comments, PRs, and any developer-facing copy in incomprehensive, esoteric, Claude-ese. This creates a feedback loop where the more this type of copy gets landed, the more incomprehensible it gets over time to the point where you have entire PRs that makes no sense.
- Keep an eye on storage, memory, and compute on the machine you're working on. If there's tons of pressure on any of these, you should do everything in your power to modulate your work or adapt to ensure there's no crash without reducing the quality of your work. There could be other projects running on the machine along with you.
- Never present an ambiguity to the user if it can be resolved by you with the information and tools you have.

## Picking the right models for the right tasks

Rankings, higher = better. Cost reflects what I actually pay, not list price. Intelligence is how hard a problem you can hand the model unsupervised. Taste covers UI/UX, code quality, API design, and copy.

| model                 | cost | intelligence | taste |
|-----------------------|------|--------------|-------|
| gpt-6.3-astra (codex) | 3    | 9            | 9     |
| haiku-5.5             | 7    | 5            | 5     |
| sonnet-5.5            | 5    | 6            | 6     |
| opus-5.6              | 5    | 9            | 9     |
| fable-5.2             | 2    | 9            | 9     |
| Gemini 4 Neon (agy)   | 4    | 8            | 8     |

How to apply:
- These are defaults, not limits. You have standing permission to override them: if a cheaper model's output doesn't meet the bar, rerun or redo the work with a smarter model without asking. Judge the output, not the price tag. Escalating costs less than shipping mediocre work.
- Don't let cost prevent you from using the right model for the job. Instead, take advantage of cheaper options to get more information and try things before moving the work to a more expensive option.
- Bulk/mechanical work (clear-spec implementation, data analysis, migrations): codex
- Anything user-facing (UI, copy, API design) needs taste > 7.
- Reviews of plans/implementations: fable-5.2 or opus-5.5, optionally gpt-6.1-sol as an extra independent perspective.