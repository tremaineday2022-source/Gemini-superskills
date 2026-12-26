# UX Flow & State Completeness Reference

## 1. 5-State Screen Audit Matrix

| State | Amateur Trap | Pro UX Pattern |
| :--- | :--- | :--- |
| **Empty** | Blank white void or raw `"No data"` | Crisp illustration/icon + 1-line explanation + direct primary action button |
| **Loading** | Full-screen spinner hiding everything | Layout-matched shimmer skeletons preserving header & navigation |
| **Error** | `"Error 500: Internal failure"` | Plain-English reason + preserved user input + `"Retry"` / `"Check connection"` action |
| **Overflow** | Text breaks cards or clips silently | `line-clamp` + tooltip/expand + search/filter chips |
| **Success** | Ambiguous silence after click | Immediate optimistic feedback + unobtrusive toast or state transition |

## 2. First-30-Seconds Onboarding Rule
- Show real value *before* forcing a 10-step signup wall whenever possible.
- Pre-populate sample data or 1-click starter templates so users experience the "Aha!" moment within 30 seconds.
