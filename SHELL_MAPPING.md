# P01 shell: screens, API and rules

## Screen parts

| Part | File | API | Rule |
| --- | --- | --- | --- |
| Sign-in, sign-up, invitation, new password | `web/src/pages/Auth.tsx` | `/auth/*` | 10 tries a minute per address |
| Choose a business | `web/src/App.tsx` (`ChooseBusiness`) | `/auth/switch`, `/auth/refresh` | Active members only |
| Top bar: business, role, account | `web/src/App.tsx` (`Shell`) | `/auth/me` data in the session | Always visible |
| Menu and page rules | `web/src/nav.ts` | Rules repeated on the server | Role and plan |
| Search (Ctrl+K) | `web/src/Palette.tsx` | `/search` | Only records the person may open |
| + New | `web/src/Palette.tsx`, `nav.ts` | None | Hidden when the business is read-only |
| Dashboard | `web/src/pages/Dashboard.tsx` | `/dashboard` | A figure the role may not see is not sent |
| Platform page | `web/src/pages/Admin.tsx` | `/admin/*` | Platform admin only |
| Texts, numbers, dates | `web/src/i18n.ts`, `web/src/locales/en.ts` | None | English released |

## Change map for users

| Before | Now |
| --- | --- |
| Menu groups | Same names and pages. An accountant starts with Money, a CFO with Reports |
| No search over the whole business | Ctrl+K or the Search button |
| New records only from their own page | Also from + New |
| Role in small text beside the name | Role beside the business name |
| A page without permission showed an error | It says which role or plan is missing |

## UI evidence

| Check | Result |
| --- | --- |
| UI-01 task clarity | Each role opened all its menu pages and all its New items in the running app. Not tried with a real user |
| UI-02 backend truth | Dashboard figures come from the API; search and saving were checked against the database |
| UI-03 hierarchy | First view per role: `role-*-dashboard.png` |
| UI-04 states | Loading, empty, error, offline, no access, read-only, access removed: `ui_results.json` |
| UI-05 responsive and accessible | 390, 768 and 1366 px; keyboard, focus, names. Limits in GAP-049 |
| UI-06 references | NOT_RUN: no authorised screens. Own design (GAP-047) |
| UI-07 continuity | All old pages and addresses still work. The P00 screen probe was repeated |
| UI-08 real evidence | Screenshots of the running app with made-up data. Test environment, see `P01_SUBMISSION.md`, section 1 |
| UI-09 consistency | Same colours, cards, tables and buttons as before; shared parts in `ui.tsx` |
| UI-10 maturity | Own task-first design, no copying |
| UI-11 firewall | No new business function. Search and New were required by PB-R01-05 |

## Configuration review

| Item | Result |
| --- | --- |
| Secrets in the source | None. A fixed database password in `DesignTimeDbContextFactory.cs` was removed |
| Missing connection text or a short signing key | The API does not start and says which setting is missing |
| Database login | Must be a normal login. `api/scripts/create-app-login.sql` makes it |
| Packages | Exact versions in one file, exact EF tool version |
| Server language | Texts and CSV files no longer depend on the computer's language |
