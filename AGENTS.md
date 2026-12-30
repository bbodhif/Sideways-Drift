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

## Current architecture findings
- The uploaded game archive extracts to a single large `index.html` containing the game and its inline JavaScript.
- The current multiplayer implementation is in the `NET` module inside `index.html`.
- That implementation calls `window.claude.use('room')`, joins the `cars-1` room, and uses room peer/presence callbacks.
- The current archive contains no Supabase client integration. Do not assume Supabase is active in this build.
- Other account/cloud-save features also call Claude-specific APIs (`window.claude.use('db')` and `window.claude.use('user')`). Keep those separate from the multiplayer investigation.

## Multiplayer priority
- Diagnose the existing Claude room connection and its failure handling first.
- The game currently tells players they need Claude accounts and owner invitations. This conflicts with the requested public-lobby experience.
- Before replacing the transport, document the required behavior: public lobby discovery, create/join/leave, map and player metadata, player car/build sync, driver-state updates, reconnect/heartbeat, and stale-player cleanup.
- Do not add Supabase credentials or other secrets to the HTML or repository. Any replacement backend must use an approved public client key only where appropriate and keep privileged secrets server-side.
- Verify with two independent clients before calling multiplayer fixed.

## Reporting
For every change, report files changed, tests actually run, results, and remaining limitations. If a test was not run, say so.
