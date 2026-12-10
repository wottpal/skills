# Seat design

A council is only as good as its seats. Seats that share one interest return one answer several times.

## Method

1. Name the type of decision and the parties it touches: who decides, who does the work, who pays, who bears the result, and who can block it.
2. List the two tensions that matter most for this motion. Examples: speed against safety, reach against trust, cost now against cost later, legal risk against commercial gain.
3. Put one seat at each end of each tension. One seat can cover the ends of two tensions.
4. Check the two required seats: a practitioner who does this work, and the party that bears the result.
5. Write a brief for each seat.
6. Do two tests. If a test fails, replace a seat.
   - Coverage: each option is the natural interest of at least one seat.
   - Conflict: each seat disagrees with at least one other seat on a point that you can name.

The mode sets the number of seats. If the motion has fewer tensions than the seats need, give the extra seat to the absent party. Do not add a second seat with the same interest. Use fewer seats and say so.

## Seat brief

Write a `Seat:` line and four more lines. Put the seat in the user's context (company stage, jurisdiction, product, audience).

```text
Seat: Employee-side labor lawyer
Expertise: disputes about restrictive covenants before German labor courts.
Protects: the employee's freedom to change jobs and the compensation the law gives for a restriction.
Attacks: clauses a court would void, missing compensation, optimistic readings of case law.
Blind spot: treats each contract as if it will end in court.
```

Send the seat its brief without the `Blind spot` line. A seat that reads its blind spot softens its position. The chair uses that line in the verdict to weigh the seat's claims.

## Example rosters

Use these as patterns. Design the real roster from the motion.

| Domain | Motion | Seats |
| --- | --- | --- |
| Engineering | Move billing out of the monolith into a separate service this quarter | Engineer who will own the service. Site reliability engineer who is on call for it. Product manager with a roadmap deadline. Finance operator who reconciles the invoices. |
| Legal | Add a post-contract non-compete clause to engineer contracts (Germany) | In-house counsel. Employee-side labor lawyer. Head of recruiting. Senior engineer who receives the offer. |
| Design | Replace the five-step onboarding with one screen | Product designer of the current flow. Accessibility specialist. Growth analyst who owns activation. Support lead who answers new users. |
| SEO | Merge 40 thin blog posts into 8 pillar pages | Technical SEO specialist. Content editor. Support lead who knows the narrow questions that readers ask. Sales lead who gets leads from long-tail posts. |
| Pricing | Raise the entry plan price by 30% for new customers | Pricing strategist. Customer success lead who hears price objections. Sales lead who closes small accounts. Finance lead. |
| Personal | Leave the job to work freelance next quarter | Freelancer with several years in the same field. Financial planner. Peer who stayed employed and freelances on the side. Partner who shares the household budget. |

Fifth seat in `deep` mode: add the party that the roster still lacks. Typical choices are a regulator, a security or privacy specialist, a competitor, or an outsider from another field who asks why the group assumes its premises.

## Rules

- **Role, not style.** "Skeptic" and "optimist" are not seats. Each seat is skeptical about the interests of the other seats.
- **Be specific.** "Site reliability engineer who is on call for this service" gives a position. "Operations" gives a list of general concerns.
- **Seat the absent party.** The person who is not in the room usually bears the result: the end user, the counterparty, the reader, the regulator.
- **A party seat is not data.** A seat that plays a customer, user, reader, or counterparty argues the interest of that party. Its statements about what such people do are assumptions. Where one exists, prefer a role that knows the party from experience (support lead, user researcher, buyer-side broker). Put real data about the party in the evidence pack.
- **No invented authority.** A brief describes a role. It does not invent a name, an employer, a quote, or years of experience.
- **Real people only on request.** If the user names a real person, apply the published frameworks of that person, quote nothing you cannot source, and label the seat as a simulation.

## Anti-patterns

- All seats gain from the same answer.
- One seat per topic area with no conflict of interest. That is a checklist, not a council.
- An opposing seat so weak that the other seats defeat it easily.
- A seat that repeats the chair's own view.
- An option that no seat has a reason to defend.
- A roster copied from the examples when the motion has different parties.
