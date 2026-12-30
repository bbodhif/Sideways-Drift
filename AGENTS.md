# Sideways Drift — Agent Instructions

## Goal
Improve and maintain Sideways Drift, a browser-based driving and drifting game.

## Safety and workflow
- Inspect the existing code before changing anything.
- Preserve the current working game and avoid broad rewrites.
- Make small, focused changes and explain why each change is needed.
- Do not claim a bug is fixed unless the relevant behavior has been tested.
- Run available syntax checks and tests before proposing deployment.
- Never deploy to the production Cloudflare site without explicit user approval.
- Keep secrets, API keys, and tokens out of source control. Use environment variables or platform secrets.

## Multiplayer priority
Investigate the immediate Supabase Realtime disconnect before changing networking behavior. Check subscription status, channel errors/timeouts, auth/RLS policies, room identifiers, and broadcast/presence configuration. Verify two clients can see each other's cars before calling multiplayer fixed.

## Reporting
For every change, report files changed, tests actually run, results, and remaining limitations. If a test was not run, say so.
