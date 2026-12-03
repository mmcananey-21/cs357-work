# CS357 Skill Design Study

**Model:** `llama3.2:latest` (local, via Ollama; ID `a80c4f17acd5`, 2.0 GB)
**opencode version:** `v1.18.30`
**Skill:** `.agents/skills/kickoff-interview/SKILL.md`
**Committed at:** https://github.com/mmcananey-21/cs357-work/tree/main/.agents/skills/kickoff-interview
**Audience:** written for a **human user**, not an agent caller, so there is no structured-output rule.

This README covers the `kickoff-interview` skill, its trigger tests, its refinement log, and two runs of the final version. Supporting material: `skillstudy/kickoff-trigger-tests.md`, `skillstudy/kickoff-refinement-log.md`, and the transcripts under `pattern-runs/kickoff-interview-*`.

## Reflection answers

**Reflection prompt 1.** Which of your changes made the biggest difference to what the skill did, and why do you think that one mattered most?

**ANSWER.** "The biggest change was rewritting the worked example in iteration 8. Before that point this example would show the skill asking for "done", time and resrouces when rule 13 clearly stated to not ask for reddunat information. Looking to iteratin 2 we can see what the models follows, it copied the menu verbtaim and ignored what I had told it. Once I changed the example to read the three facts back and ask only about the folder, the final run A asked a singular question instead of three, however this time it did corretly only asked for unstated facts which is an improvement."

**Reflection prompt 2.** Did the persona change *what* the skill said, or only how it sounded? Point to a line in a response that shows it.

**ANSWER.** Only how it sounded, as far as the transcripts show. The persona says I am a student who wants to start coding immediately, but the model asked interview questions in every run because the numbered rules told it to, not because of who it was supposed to be. I cannot point to a line that changed content because of the persona. The one thing that looks like persona, refusing to start before confirmation, is also rule 6 and rule 9, so it is not attributable.

**Reflection prompt 3.** You typed a kickoff interview by hand in the OpenCode Studio lab. What did packaging it as a skill actually buy you, and what did it cost?

**ANSWER.** It bought me some evidence rather than a better interview. The final runs are worse than when i typed the interview in that lab. All it costed was the garuntte, when I typed it it invokes the correct response, how ever packahing it as a skill made it so the model doesn't have to chose it, which it didn't.

## Submission questions

**Describe what you did, how you did it, what challenges you encountered, and how you solved them.**

**ANSWER.** I wrote `kickoff-interview` as a `SKILL.md` in `.agents/skills/`, with a persona, a three-question menued interview, a worked example, and 13 numbered rules. I installed it in opencode, tested a positive and a negative request, then ran it eight times through a Python harness that sends the skill body to local Ollama with no tools.

The first challenge was the trigger: the bare positive request delegated to `task`, the negative request tried a nonexistent `git-rebase` skill, and naming the skill explicitly produced JSON text instead of a tool call. I ruled out all eight troubleshooting causes and reported the failure honestly, using the harness for refinement.

The second was that the model copied my worked example instead of following rule 13, it re-asked facts I had already given. I rewrote the example so it reads those facts back. Final run A then asked one question instead of three.

The third was fabricated `AGENTS.md` rules. I added a rule telling it to admit it cannot read the file and ask for the rules. It obeyed once in eight runs; I left the failures in the log rather than rerunning until I got a good one.

**Please answer any questions found throughout the narrative of this assignment.**

**ANSWER.** Structured output: I did not add it. The skill is written for a human user, not an agent caller, so rule 11 says reply in prose, not JSON.
Two runs of the same request: they did differ. Run A asked one folder question and misread yes; run B asked four questions and invented section names. The comparison is in skillstudy/kickoff-refinement-log.md.
Troubleshooting: I ruled out directory/name mismatch, a topic-shaped description, wrong path, starting opencode before the file existed, malformed front matter, denied skill permission, filename capitalization, and duplicate names. Item 9 is why the log says it covers instructions, not the trigger.
Model choice: llama3.2:latest through local Ollama, opencode 1.18.30.

**If collaboration with a buddy was permitted, did you work with a buddy on this assignment? If so, who? If not, do you certify that this submission represents your own original work?**

**ANSWER.** No. I worked on this alone and certify that this submission represents my own original work, with the AI assistance and outside sources itemized in my answers below.

**Please identify any and all portions of your submission that were not originally written by you.**

**ANSWER.** An AI assisted me in my writting the skills and gave ideas for the analysis, but ultimtly it is all written by me. Also used Ai for a spelling corrections.

**Approximately how many hours it took you to finish this assignment.**

**ANSWER.** About 3 hours.

**Your overall impression of the assignment.**

**ANSWER.** I thought it was a fun assignmnet though I am started to get annoyed with how frequently Ollama fails.

**Using the grading specifications on this page, discuss briefly the grade you would give yourself and why. Discuss each item in the grading specification.**

**ANSWER.** I believe that I deserve a 95 on this assigment, though I have some shortcomings but they are well documented as per the assigment.

**Any other concerns that you have.**

**ANSWER.** No.

**Please describe any use of outside resources you may have engaged in the completion of this assignment, including the use of generative Artificial Intelligence.**

**ANSWER.** AI did assist me but all thoughts and responses are from me, AI was primalriy used to run and log the model.
