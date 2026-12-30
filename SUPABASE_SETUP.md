# Supabase multiplayer setup

This branch adds the database foundation for replacing the Claude-only room API.

## Supabase project
Use the existing project:
`https://adknlbhkbotywfdhanct.supabase.co`

The browser must use only the project's publishable key. Never use a service-role key in the game, GitHub, or browser.

## One-time dashboard setting
In Supabase Dashboard → Authentication → Sign In / Providers, enable **Anonymous Sign-Ins**. The browser transport will use Supabase anonymous auth so RLS can associate lobby and player rows with a real `auth.uid()`.

## Apply the schema
Run the contents of `supabase/migrations/202612300001_public_lobbies.sql` in the Supabase SQL Editor.

This creates:
- `sd_lobbies`: public lobby directory and map/capacity metadata.
- `sd_lobby_players`: authenticated anonymous player roster, vehicle/map state, and heartbeat timestamps.
- RLS policies: public discovery, owner-only lobby management, and self-only player-row writes.
- Realtime publication for both tables.

## Not yet implemented
The migration is only the database foundation. The browser adapter still needs to replace the existing `window.claude.use('room')` calls, preserve the current `NET` API, implement realtime broadcast/presence for high-frequency driving state and build sync, and add stale-player cleanup. Do not call multiplayer fixed until two independent clients have been tested.
