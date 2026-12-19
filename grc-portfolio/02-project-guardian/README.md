# Project Guardian Case Study

**Document:** [Project-Guardian-Case-Study.pdf](./Project-Guardian-Case-Study.pdf)
**Type:** Case study (condensed; the code is private, and I can give a demo on request)

## The problem

Vendor security reviews usually go the same way: someone reads through the packet a potential vendor sends, the team meets to review a summary, and then they vote. With that much material, details slip through the cracks, especially when a vendor leaves out part of the story. One missed gap can turn a low-risk vendor into a high-risk one.

## What Guardian does

Guardian is an AI-powered tool that reviews vendor security documentation. It writes a summary for the review team and a list of follow-up questions for a human reviewer to send to the vendor.

## My role

I designed the architecture and the security controls, then directed the build with Claude Code as my AI coding assistant. I tested every control myself and documented the results. While building, I wrote down each loophole or risk I could see and created a countermeasure for it.

## Security design highlights

| Control | Why it matters |
|---|---|
| Role-based admin access | Limits what each user can see and change |
| Encrypted storage | Protects customer reports if storage is exposed |
| Private admin access | Keeps the admin panel off public networks |
| Remote kill switch | Lets an admin force a shutdown if there's an intrusion |
| Human approval of all reviews | Keeps unchecked AI output from reaching the client |

## Testing

I tested Guardian against three simulated vendor packages with planted gaps, contradictions, and public incidents the vendors left out. I scored each run against a separate answer key. The examples come from documents publicly filed with the SEC.

## What's next

The risk register and gap assessment for Guardian are the next two projects in this portfolio.
