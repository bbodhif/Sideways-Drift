# Multiplayer diagnosis

## Confirmed from the current game source

- The multiplayer module is `NET` inside the single `index.html`.
- It obtains a room with `window.claude.use('room')`.
- It subscribes to `room.onPeers` and `room.onConnection`.
- It joins a secondary room with `room.join('cars-1')`.
- It sends player state and car builds through `room.presence(...)` and peer presence callbacks.
- There are no Supabase imports, `createClient` calls, or Supabase references in this archive.
- The connection error handler explicitly tells players the page must be opened inside Claude and that the owner must invite other users.

## Root cause for the Cloudflare-hosted copy

The game is running as a standalone website, not inside Claude's hosted artifact environment. Therefore `window.claude.use('room')` is not a supported multiplayer transport on the Cloudflare site. The existing code can wait for the Claude room API and then fail; changing Supabase settings cannot fix this code because this version does not call Supabase.

## Required replacement

Implement a transport adapter for a supported backend (the intended Supabase project, if still available) while keeping the existing `NET` public interface stable for the driving simulation.

Minimum requirements:
1. Public lobby discovery, create, join, leave, and map metadata.
2. Stable player identity/name and unique session IDs.
3. Driver state updates (position, rotation, velocity, map, vehicle) with rate limiting and interpolation.
4. Car build/customization synchronization.
5. Heartbeat, stale-session cleanup, reconnect/backoff, and clear connection states.
6. Supabase Row Level Security and Realtime policies that allow intended public-lobby behavior without exposing service-role secrets.
7. No service-role key or privileged credential in browser code or Git.
8. Two independent browser/device test before calling multiplayer fixed.

## Current blocker

The source archive does not contain a Supabase client or configuration. Before implementing the replacement, confirm the Supabase project is still intended and provide the project URL and **publishable/anon client key** through a secure Cloudflare environment configuration workflow. Never paste a service-role key into chat or embed one in the HTML. The project URL previously recorded for this game is `https://adknlbhkbotywfdhanct.supabase.co`; verify it is still the correct project before use.
