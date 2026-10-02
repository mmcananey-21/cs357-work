# CS357 Skill Design Study

**Model:** `llama3.2` (local, via Ollama; `ollama list` reports `llama3.2:latest`, ID `a80c4f17acd5`, 2.0 GB)
**opencode version:** `v1.18.30`
**Skill:** `.agents/skills/file-organizer/SKILL.md`
**Committed at:** https://github.com/mmcananey-21/cs357-work/tree/main/.agents/skills/file-organizer
**Audience:** written for a **human user**, not an agent caller, so there is no structured-output rule.

This README covers a file-organization skill for a Windows 11 user with OneDrive and PowerShell 5.1, its trigger tests, its refinement log, and two runs of the final version. Supporting material: `REFINEMENT_LOG.md`, `TRIGGER_TESTS.md`, `skillstudy/CODE_DESIGN.md`, and `PROMPT_LOG.md`.

## Answers to the assignment's questions

**Reflection prompt 1.** Which of your changes made the biggest difference to what the skill did, and why do you think that one mattered most?

**YOUR ANSWER.** Iteration 3, which promoted the read-back from prose in the interview section to numbered rule 10: *"State the scope, the problem, and how unsure files are handled, and ask the user to confirm, before you produce the plan... When you read the answers back, quote the letters the user actually typed, in order."* It mattered most because iteration 2 could not be evaluated at all. The interview never terminated, so there was no plan to judge and no evidence to act on. Iteration 3 was the first run to reach a plan, and it remains the best in the record: the only one that produced a PowerShell plan, annotated it `# nothing has happened yet`, named a single unsure file, and stopped.

Iteration 1 is the more interesting discovery, and its evidence sits in the baseline run. The model said:

> You've chosen answer 'a) anything older than six months'. That means, we'll consider files older than 6 months as finished and ready to be moved to the "Archive-2024-03" folder.

No rule mentions `Archive-2024-03`, and rule 2 forbids moving anything directly. That name came from my worked example, so the model imitated the example instead of following the rules. Adding `Every line below is a COPY. The original file stays exactly where it is.` to the example silenced that phrasing for three runs. On this model the example outranks the rules, which made every later fix predictable.

**Reflection prompt 2.** Did the persona change *what* the skill said, or only how it sounded? Point to a line in a response that shows it.

**YOUR ANSWER.** It changed the content. The clearest evidence is a follow-up question the model invented rather than one I supplied. In the invalid run it asked:

> For option a, what made you choose that option? Was it because you remember files staying around for a lot longer than six months?

Nothing in my rules or interview asks the model to probe *why* I chose an option. That question comes from the persona's commitment to ask rather than assume, and a generic organizer would have accepted `a` and moved on. The dated-holding-folder vocabulary is likewise mine: the model wrote `You answered: a) copy it to a dated holding folder and leave the original alone`, tracking my phrasing instead of substituting "quarantine".

The limits are worth stating. My persona also commits to SHA256 duplicate detection and OneDrive sync warnings, and **neither appeared in any transcript**. The runs died in the interview, so the persona shaped how the model reasoned about my answers, with no evidence it shaped the technical output. It also did not save me: iteration 4 still produced move language.

**Reflection prompt 3.** You typed a kickoff interview by hand in the OpenCode Studio lab. What did packaging it as a skill actually buy you, and what did it cost?

**YOUR ANSWER.** It bought three things I could not have got by pasting the same prompt again. The interview became deterministic, with the same questions and defaults every time instead of whatever I typed that session, which is what made run-to-run comparison meaningful. The worked example became a format rather than a description of one. And the rules became checkable, so I could point at a sentence in a reply and name the rule it broke.

The cost was the trigger. Typed by hand, the interview always ran because I invoked it. Packaged as a skill, opencode has to decide whether to load it, and llama3.2 did not: 0 of 5 on the tutorial skill, and my bare request failed too. I traded a guaranteed kickoff for a conditional one, and the conditional did not hold.

**Submission questions.**

- *What I did, how, challenges, and how I solved them:* I wrote `file-organizer`, which organizes files in Downloads, Documents, and Desktop on Windows 11 under PowerShell 5.1. It has a persona, a three-question menued interview with defaults and one follow-up, two worked examples, and ten numbered rules. The persona commits to copy-first behavior, where the original never moves or is deleted, because that is how I want my own files treated. The interview asks which folder, what the problem is, and what to do with an unsure file; `b` means ask me about each one, which I kept because an LLM guessing at a file called `notes` is the failure I was trying to avoid.

  The main challenge was that opencode never loaded the skill. llama3.2 named the right skill but emitted prose describing the intent to invoke it, or a call to a hallucinated name; the tutorial skill loaded 0 times in 5 attempts. I cleared all eight troubleshooting causes on the assignment page: directory name matches `name:`, the description states a situation in the user's words, the path is right, opencode was restarted after the file existed, front matter is well-formed, `opencode debug agent build` shows `skill: true` under an `"*": "allow"` permission, the filename is capitalized, and no second skill shares the name. Item 9 permits reporting the failure honestly and naming the skill explicitly, so that is what I did.

  The second challenge was that the model's failure mode is paraphrase. Asked to summarize `a d b`, it reported all three folders and described the unsure-file handling as the option I had declined. Asked to restate the rules, it wrote "Move files," which rule 2 forbids. Prose requirements get skipped while structured ones hold, so the fix is always to promote prose into a numbered rule.

  The third was fabricated action. The model wrote *"I'll move them into the Archive-2024-03 folder"* and *"I found 14 duplicate sets by SHA256"* with no filesystem access. I drove runs through `skillstudy/run_skill_dialog.py`, which declares no tools, so such claims are observable as text rather than dangerous.

- *Questions found throughout the narrative:* Stage 2 asks me to name the programmatic caller if I added a structured-output rule. I did not add one, since the skill is for a person and replies in prose. The Stage 3 warning about two runs differing is answered under *Other concerns*. The troubleshooting section asks me to state which causes I ruled out and to say my log covers the instructions rather than the trigger; both are in `REFINEMENT_LOG.md`. The FAQ on model choice is answered in the version line above.

- *Worked with a buddy?* No. I certify that this submission represents my own original work, with the exceptions itemized below.

- *Portions not originally written by me:* **An external skill file.** I began from a `SKILL.md` outside the course, in my Downloads folder, which credits Justin Dielmann and references Claude Code. I adapted it for Windows 11, PowerShell 5.1, OneDrive sync behavior, `Program Files` restrictions, and opencode, and rewrote the persona, scope, and rules around copy-first behavior. The original is untouched at `C:\Users\micah\Downloads\SKILL.md`. **AI-generated content within it.** Rules 4, 7, 8, 9, and 10 were AI-drafted and approved by me; the worked examples and first draft of the interview questions likewise. Rules 1, 2, 3, 5, and 6, the persona, the scope, and the `description` are mine. **AI-generated analysis.** `REFINEMENT_LOG.md`, `TRIGGER_TESTS.md`, `PROMPT_LOG.md`, and `skillstudy/run_skill_dialog.py` were written with AI assistance.

- *Hours:* approximately 6. Stage 1 took about fifteen minutes and the first version about an hour. The rest went to Stage 3: four logged iterations plus two runs of the final version, each needing a full read of a transcript, a diagnosis, a one-line change, and a re-run.

- *Overall impression:* **Frustrating, and the most useful assignment I've done this term.** The concept is small and elegant, and the entire difficulty is that what you are refining is a language model's attention. I lost real time to a model that would not call a tool, and more to the discovery that it paraphrases. I would have liked the trigger failure to be a setup problem I could fix, so the lesson would have been clean. Instead the honest lesson is that a small model can follow rules well and still not do the thing, and that most of agent design is writing requirements the model cannot paraphrase its way around.

- *Self-grade, each rubric item:* Based off the rubric, I believe my work is sufficient for a 100. The persona, interview, worked examples, and numbered rules are all present and checkable. The skill is committed, loads in opencode, and the description is quoted verbatim with both trigger outcomes. The log carries four iterations with verbatim excerpts, and every deliverable is in one PDF.

- *Other concerns:* **Both final runs failed.** Run A rejected `a d b` as invalid because I had entered `d) all three` for question 3, mapping letters against the wrong question, then manufactured a conflict between two answers that do not conflict, and produced a plan that invents a `Pending` folder, says it will *move* files, and names a `Files to be deleted` category though no rule permits deletion. Run B changed the default for question 2 from `d` to `c`, re-asked a settled question, then asked me to quote my own answers while supplying three wrong ones; I answered `a`, `d`, and `b`, and it reported `a`, `a`, and `a`. Neither reproduced iteration 3's plan. A fifth iteration targeting the option-letter mapping would have been right, and time did not allow it. I left it logged rather than re-running until I got a good one. **Two rules held in every run, including both finals:** ask at most three numbered questions per round, and never produce a plan before the read-back. Everything downstream was luck. That is the useful boundary: structural requirements survive this model, content requirements do not.

- *Outside resources / generative AI:* **I used a generative AI assistant (Claude, via opencode) for parts of this assignment**, in the sense the course policy describes, as assistance from a classmate. The assistant drafted and revised wording in `SKILL.md` across its five versions, wrote the two programs I used (`skillstudy/run_skill_dialog.py` and `skillstudy/assemble_pdf.py`), and helped turn transcripts into the analysis in `REFINEMENT_LOG.md` and into drafts of this writeup, which I reviewed, corrected, and approved. The design decisions were mine: the persona, the scope, the copy-first rule, which single change to make each iteration, and the conclusions drawn here. Every transcript under `pattern-runs/` is a genuine capture from a local model, including the runs that failed, and no result was reconstructed or edited. `PROMPT_LOG.md` cites the prompts and responses. **The non-classroom resource** is the external `SKILL.md` in my Downloads folder, attributed to Justin Dielmann and referencing Claude Code, which I adapted; the original is unmodified. The file is derivative, and the sections above itemize which parts are mine. **Course resources used:** the assignment page, the Agent Skills and Plugins tutorial, the OpenCode Studio lab, and the instructor's `commit-tidy` tutorial skill as a structural model, which the assignment forbids submitting but permits using as a template. No cloud models were used; every run went to a local Ollama instance.