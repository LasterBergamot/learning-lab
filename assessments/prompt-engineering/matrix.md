# Matrix: Prompt engineering

- **Subject id:** `prompt-engineering` · **ID prefix:** `PE`
- **Levels, lowest first:** Novice (`NOV`), Intermediate (`INT`), Advanced (`ADV`). Cumulative:
  a level includes everything below it.
- **Imported:** 2026-11-27

## Source

The matrix as pasted, verbatim. Never edit this section.

```text
Novice    Intermediate    Advanced
Awareness of the prompt engineering term and why it’s used to shape model behavior and outputs.     Understanding the purpose/scope of prompt engineering and how prompts influence model behavior.     
Awareness of core components (role, context, instructions).  


Awareness that prompts should be structured. 
    Understanding the role, context, and instructions purposes in prompts. 


Awareness of more advanced components: audience, output format, and constraints. 
    
Awareness of frameworks as instance.     Understanding the difference between prompts with and without frameworks. 
 
Awareness of the importance of using different frameworks for different tasks. 
 
Understanding at least three different frameworks.
    Ability to explain how to select and compose components and prompting frameworks to complete a specific task.  
Awareness of the difference between system and user prompts in examples.         Understanding when and why to use system vs user prompts to guide LLM behavior.  


Understanding the distinction between application-level system prompts and model-level system prompts.


    Ability to explain how to design system prompts and user prompts that complement each other and prevent conflicts in multi-turn conversations. 
Ability to explain how to design robust and sophisticated prompts to prevent attempts to override system instructions by user prompts.

Awareness that LLM can format output.     Understanding LLM output format capabilities and limitations, including which format type LLM can generate and which it cannot.  
 
Awareness that adding specific formatting examples to input data will influence the output format.
    Awareness of proprietary formats that particular LLMs generate well.  
Awareness that LLMs can process input data in different formats (JSON, XML, CSV, etc.).      Understanding the prompt structure to explain to the LLM how to process structured data.    Awareness of which input data format is more efficient for particular LLMs and tasks. 
Awareness that LLM behavior can be customized using different parameters (alongside prompts).




Understanding temperature and max tokens and their visible effects. 
    Awareness of advanced parameters by name and purpose (top-p, top-k, presence/frequency penalties, stop sequences). 


Awareness that advanced parameters can be set through API. 
    Ability to explain each parameter's function (temperature, max tokens, top-p, top-k, presence/frequency penalties, stop sequences) and when to use it.  
Awareness of the typical tuning cycle. 


Awareness that prompt tuning is iterative process. 
    Understanding an iterative prompt tuning workflow (measure → adjust → compare) with examples.      Ability to explain how to use evidence and metrics to refine prompts.  
Awareness of the existence of different approaches for prompting to achieve better outcomes. 






Awareness of zero-shot vs few-shot from examples. 
    Understanding when to use zero-shot vs. few-shot prompting, including their benefits and limitations.  






Awareness of Chain-of-Thought (CoT) and prompt chaining techniques from examples. 
    In-depth understanding of how Chain-of-Thought (CoT) and prompt chaining work, when to use them, and their benefits and limitations.     Awareness of which prompt technique yields better results (with less effort) for particular tasks.  
In-depth understanding of how Chain-of-Thought (CoT) and prompt chaining work, when to use them, and their benefits and limitations.     Awareness of which prompt technique yields better results (with less effort) for particular tasks.  

Awareness that models hallucinate and outputs can reflect biases.     Awareness that hallucinations and biases can be addressed with appropriate strategies.  
Ability to identify hallucinations and biases in outputs.  
    Understanding strategies to reduce hallucinations and bias in LLM outputs.  
Awareness of data protection and security principles, including what must not be shared with LLM tools. 
Awareness of what steps need to be taken to obtain permission to use LLM.  
    Awareness of common OWASP-10 vulnerabilities in prompts/outputs, such as prompt injection, jailbreak attacks, sensitive information disclosure, overreliance, insecure output handling, logging/sharing exposure, insecure plugin/tool use/excessive permissions, data poisoning via RAG/context, multimodal payloads.     In-depth understanding of common OWASP-10 vulnerabilities in prompts/outputs, such as prompt injection, jailbreak attacks, sensitive information disclosure, overreliance, insecure output handling, logging/sharing exposure, insecure plugin/tool use/excessive permissions, data poisoning via RAG/context, multimodal payloads. 
```

## Normalised

One row per competency per level. IDs are stable once assigned: a re-import keeps the existing
IDs and adds new ones. Area names were added at import; the source has no topic column.

| ID | Area | Level | Competency |
|----|------|-------|------------|
| `PE-01-NOV` | Purpose and scope | Novice | Awareness of the prompt engineering term and why it’s used to shape model behavior and outputs. |
| `PE-01-INT` | Purpose and scope | Intermediate | Understanding the purpose/scope of prompt engineering and how prompts influence model behavior. |
| `PE-01-ADV` | Purpose and scope | Advanced | — |
| `PE-02-NOV-a` | Prompt components | Novice | Awareness of core components (role, context, instructions). |
| `PE-02-NOV-b` | Prompt components | Novice | Awareness that prompts should be structured. |
| `PE-02-INT-a` | Prompt components | Intermediate | Understanding the role, context, and instructions purposes in prompts. |
| `PE-02-INT-b` | Prompt components | Intermediate | Awareness of more advanced components: audience, output format, and constraints. |
| `PE-02-ADV` | Prompt components | Advanced | — |
| `PE-03-NOV` | Prompting frameworks | Novice | Awareness of frameworks as instance. |
| `PE-03-INT-a` | Prompting frameworks | Intermediate | Understanding the difference between prompts with and without frameworks. |
| `PE-03-INT-b` | Prompting frameworks | Intermediate | Awareness of the importance of using different frameworks for different tasks. |
| `PE-03-INT-c` | Prompting frameworks | Intermediate | Understanding at least three different frameworks. |
| `PE-03-ADV` | Prompting frameworks | Advanced | Ability to explain how to select and compose components and prompting frameworks to complete a specific task. |
| `PE-04-NOV` | System vs user prompts | Novice | Awareness of the difference between system and user prompts in examples. |
| `PE-04-INT-a` | System vs user prompts | Intermediate | Understanding when and why to use system vs user prompts to guide LLM behavior. |
| `PE-04-INT-b` | System vs user prompts | Intermediate | Understanding the distinction between application-level system prompts and model-level system prompts. |
| `PE-04-ADV-a` | System vs user prompts | Advanced | Ability to explain how to design system prompts and user prompts that complement each other and prevent conflicts in multi-turn conversations. |
| `PE-04-ADV-b` | System vs user prompts | Advanced | Ability to explain how to design robust and sophisticated prompts to prevent attempts to override system instructions by user prompts. |
| `PE-05-NOV` | Output format | Novice | Awareness that LLM can format output. |
| `PE-05-INT-a` | Output format | Intermediate | Understanding LLM output format capabilities and limitations, including which format type LLM can generate and which it cannot. |
| `PE-05-INT-b` | Output format | Intermediate | Awareness that adding specific formatting examples to input data will influence the output format. |
| `PE-05-ADV` | Output format | Advanced | Awareness of proprietary formats that particular LLMs generate well. |
| `PE-06-NOV` | Input data formats | Novice | Awareness that LLMs can process input data in different formats (JSON, XML, CSV, etc.). |
| `PE-06-INT` | Input data formats | Intermediate | Understanding the prompt structure to explain to the LLM how to process structured data. |
| `PE-06-ADV` | Input data formats | Advanced | Awareness of which input data format is more efficient for particular LLMs and tasks. |
| `PE-07-NOV-a` | Model parameters | Novice | Awareness that LLM behavior can be customized using different parameters (alongside prompts). |
| `PE-07-NOV-b` | Model parameters | Novice | Understanding temperature and max tokens and their visible effects. |
| `PE-07-INT-a` | Model parameters | Intermediate | Awareness of advanced parameters by name and purpose (top-p, top-k, presence/frequency penalties, stop sequences). |
| `PE-07-INT-b` | Model parameters | Intermediate | Awareness that advanced parameters can be set through API. |
| `PE-07-ADV` | Model parameters | Advanced | Ability to explain each parameter's function (temperature, max tokens, top-p, top-k, presence/frequency penalties, stop sequences) and when to use it. |
| `PE-08-NOV-a` | Prompt tuning | Novice | Awareness of the typical tuning cycle. |
| `PE-08-NOV-b` | Prompt tuning | Novice | Awareness that prompt tuning is iterative process. |
| `PE-08-INT` | Prompt tuning | Intermediate | Understanding an iterative prompt tuning workflow (measure → adjust → compare) with examples. |
| `PE-08-ADV` | Prompt tuning | Advanced | Ability to explain how to use evidence and metrics to refine prompts. |
| `PE-09-NOV-a` | Prompting techniques | Novice | Awareness of the existence of different approaches for prompting to achieve better outcomes. |
| `PE-09-NOV-b` | Prompting techniques | Novice | Awareness of zero-shot vs few-shot from examples. |
| `PE-09-INT-a` | Prompting techniques | Intermediate | Understanding when to use zero-shot vs. few-shot prompting, including their benefits and limitations. |
| `PE-09-INT-b` | Prompting techniques | Intermediate | Awareness of Chain-of-Thought (CoT) and prompt chaining techniques from examples. |
| `PE-09-ADV-a` | Prompting techniques | Advanced | In-depth understanding of how Chain-of-Thought (CoT) and prompt chaining work, when to use them, and their benefits and limitations. |
| `PE-09-ADV-b` | Prompting techniques | Advanced | Awareness of which prompt technique yields better results (with less effort) for particular tasks. |
| `PE-10-NOV` | Hallucinations and bias | Novice | Awareness that models hallucinate and outputs can reflect biases. |
| `PE-10-INT-a` | Hallucinations and bias | Intermediate | Awareness that hallucinations and biases can be addressed with appropriate strategies. |
| `PE-10-INT-b` | Hallucinations and bias | Intermediate | Ability to identify hallucinations and biases in outputs. |
| `PE-10-ADV` | Hallucinations and bias | Advanced | Understanding strategies to reduce hallucinations and bias in LLM outputs. |
| `PE-11-NOV-a` | Data protection and security | Novice | Awareness of data protection and security principles, including what must not be shared with LLM tools. |
| `PE-11-NOV-b` | Data protection and security | Novice | Awareness of what steps need to be taken to obtain permission to use LLM. |
| `PE-11-INT` | Data protection and security | Intermediate | Awareness of common OWASP-10 vulnerabilities in prompts/outputs, such as prompt injection, jailbreak attacks, sensitive information disclosure, overreliance, insecure output handling, logging/sharing exposure, insecure plugin/tool use/excessive permissions, data poisoning via RAG/context, multimodal payloads. |
| `PE-11-ADV` | Data protection and security | Advanced | In-depth understanding of common OWASP-10 vulnerabilities in prompts/outputs, such as prompt injection, jailbreak attacks, sensitive information disclosure, overreliance, insecure output handling, logging/sharing exposure, insecure plugin/tool use/excessive permissions, data poisoning via RAG/context, multimodal payloads. |

## Import notes

- **Row layout from screenshots.** The tab-separated paste was ambiguous, so rows and levels
  were taken from screenshots of the original table supplied by the learner at import. The
  source has 11 rows.
- **Duplicate (row 09, Advanced).** The Advanced cell of the prompting-techniques row holds the
  same text twice ("In-depth understanding of how Chain-of-Thought (CoT) and prompt chaining
  work…" + "Awareness of which prompt technique yields better results…"), once beside each
  Novice/Intermediate paragraph. Normalised once, as `PE-09-ADV-a` and `PE-09-ADV-b`. The Source
  keeps both copies.
- **Two statements in one cell (row 09, Advanced).** The in-depth CoT statement and the
  "which technique yields better results" statement sit in one paragraph; split into `-a` and `-b`.
- **Blank cells.** `PE-01-ADV` and `PE-02-ADV` are empty in the original table (confirmed by the
  screenshots); marked `—`. Advanced use of components is covered by `PE-03-ADV`.
- **Level placement kept as in the source.** `PE-07-NOV-b` starts with "Understanding" but sits in
  the Novice column; `PE-09-INT-b` (CoT awareness) sits in the Intermediate column.
- **Separator noise.** The double tab in the row-04 source line is one column separator.
