# UpStream 

A mentor tool aimed at guiding authors in reformalizing external Lean 4 proofs into Mathlib 4 contributions.

## Motivation
Many of mathematical proofs included in Mathlib's "1000+ Theorems in Lean" -as well as other Lean 4 formalizations of important mathematical results- are still not fully merged into the library: they exist in independent repositories, and are at best linked to. 
  The example that inspired this project is #Q33481: Arrow's impossibility theorem, as of 11/23/2026 linking to an external proof by Benjamin Davidson and Andrew Souther.
These results are, it seems, not technically hard -rather tedious- to reformat into proper Mathlib structure given that they must be reformatted entirely by hand- current AI assisstants don't refer to Mathlib rules, and Mathlib has clearly signalled that they don't prove very helpful when asked to write Mathlib-suited code.
We decided that the problem isn't in the inherent use of AI, but rather that:

1. The AI that is being used is not even trained to output Mathlib-suitable code- it is often rather optimised to close goals by any means it can.
2. The AI is prompted to write the code mainly by itself- the lack of human contribution or understanding strips away safeguards against all sorts of hallucinations.

To solve the wider issue, we have decided to fine-tune a mentor model specifically on Mathlib's declared submission rules, and create a tool in which this model is not allowed to generate formalisation code, but rather guides a user in doing so- both in the wider logcial structure and the particular formatting of the proof. 

## The full system architecture bible (includes formalization-building timeline)
![UpStream structure] ([https://link.excalidraw.com/l/8xOeyiQYedj/2bwCMv6L0Za](https://link.excalidraw.com/readonly/0GMSYxBgTXGaoBNSszEZ?darkMode=true))

Ultimaely, UpStream splits responsibilities across three functional bodies:
- **The Core (Deterministic Layer):** Python orchestrator + Lean 4 Kernel (`#lint`) Handles preprocessing, RAG retrieval over Mathlib4 rules, spec-locking, and compilation gates and data storage/management.
- **The Assistant (LLM):** A main mentor model that explains the underlying mathematics and the desired logical proof structure to the user. A smaller helper model acts more implicitly, running further checks on the output proofs. Both are trained on existing Mathlib code, and refer back to both the proof libraryitself and its proof-writing rules, contained in the tools RAG database.
- **The User:** Writes the formalisation under the model's guidance. Must posses a good understanding of the underlying mathematics an at least moderate Lean 4 coding skills, especially seeing that they must write all the formal declarations that form the skeleton of the proof with minimal guidance.

## Repository Layout
```text
UpStream/
├── modelRules/         # Our custom database of .md files containing official Mathlib rules and common external formalization GAPs with Mathlib for the model to refer to.
  ├── 29 RULEcards
  └── 7 GAPs 
├── Output_ArrowsReformalization # the directory which stores our models central test output- a reformalization of Arrows Impossibility theorem. (see its own README for structure)
├── projectDocs/          # The documentation for the project.
  ├── GAP_AUDIT # A concrete demonstration of why external Lean formalizations are often
not Mathlib compliant. Uses an external formalization of Arrow's Impossibility theorem as an example.
  └── UpStreamStructure # shows a thorough diagram of the entire technical structure of the proposed project
├── .gitignore     # Excludes .lake/, __pycache__/, and .env secrets
└── README.md
