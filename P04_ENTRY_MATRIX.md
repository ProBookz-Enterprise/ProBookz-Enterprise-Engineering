# P04: entry ways, states and rights

Made-up amounts. Not signed by finance or operations.

## 1. The same job on every way

Government fee 1,000, service charge 100, discount 10, VAT 5%, agent commission 30, agent fee 5, once paid from our bank and once from the agent's card. The effect on customer, own money, agent, VAT and profit is the same on all five ways, after the work is finished (test `The_same_job_posts_the_same_on_every_route`).

| Way | Posts | Differences that are intended |
| --- | --- | --- |
| Bulk entry, typed | On saving | No invoice. A package name is one line. Needs a customer |
| Bulk entry, file or paste | On saving | The same as typed; the file is kept |
| Quick entry | On saving, with an invoice | Can use a package, a new or walk-in customer and a first payment |
| Invoice | On saving. Profit counts when the line is finished | The agent, cash book and commission are entered with the work, line by line |
| Quotation, then invoice | Only when converted | Once only. Another VAT rate needs a yes to the new total |

## 2. What happens to a row that is not right

| Problem | Bulk entry | Other ways |
| --- | --- | --- |
| No customer, unknown name, unclear date or amount in a file | Stays on the screen with the reason. The good rows can be saved | The form asks for it |
| Negative amount or VAT, agent's card without an agent | Same | Refused |
| Same customer, service and application number as a saved job | Same, until a person says "another job" | Not checked |
| Over the limit (block) or on hold | Same; all rows of the customer together | Refused, or passed with role and reason |
| Another price than the service rule (rules are off today) | Same. Staff cannot save it; a manager, the owner or the CFO needs a reason of at least 10 letters | The same rule. A package and a converted quotation keep their own price |
| Loss | One question for all rows | A question |

## 3. States of an entry, while approvals are on

| From | To | Who | Reason | Note |
| --- | --- | --- | --- | --- |
| Pending | First approval | Manager, owner, CFO | No | |
| First approval | Final approval | Owner, CFO | No | Locked for everybody. With the setting "two people", not the person of the first approval |
| First approval | Pending | Automatic, or manager, owner, CFO | Automatic, or yes | Automatic when money, date, customer, service, application number, agent, staff or cash book change |
| Final approval | Pending | Owner, CFO | Yes | Both approvals are needed again |
| Pending, first approval | Rejected | Manager, owner, CFO | Yes | No longer in the balances |
| Final approval | Rejected | Owner, CFO | Yes | |
| Rejected | Pending | Manager, owner, CFO | No | Credit is checked again |

Finishing the work, due dates and the employee can change in every state. Every step is in the audit log and in the history of the entry.

## 4. Credit limit of 1,000, warning from 80%, set to block

| Customer owes after saving | State | Result |
| --- | --- | --- |
| 750.00 | ok | Saved |
| 850.00 | near | Saved, with a warning |
| 1,000.00 | limit | Saved, with a warning |
| 1,001.00 | blocked | Staff: refused. Manager, owner, CFO: with a reason |
| any, on hold | hold | Staff and manager: refused. Owner, CFO: with a reason |

## 5. Quotation

| Step | Result |
| --- | --- |
| Save | Number QUO. No entry, no balance, no report |
| Close as not accepted | Reason and number stay. Can be opened again. Cannot be converted while closed |
| Convert | One invoice, with employee, due date and expiry date of each line |
| Convert again | Refused |
