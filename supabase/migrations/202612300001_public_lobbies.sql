-- Sideways Drift public multiplayer foundation.
-- Apply in the Supabase SQL Editor. Requires anonymous sign-ins to be enabled
-- in Supabase Authentication settings before browser clients can create sessions.

create table if not exists public.sd_lobbies (
  id uuid primary key default gen_random_uuid(),
  owner_id uuid not null references auth.users(id) on delete cascade,
  name text not null default 'Open lobby' check (char_length(name) between 1 and 40),
  map_id smallint not null default 0 check (map_id between 0 and 7),
  max_players smallint not null default 8 check (max_players between 2 and 8),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.sd_lobby_players (
  id uuid primary key default gen_random_uuid(),
  lobby_id uuid not null references public.sd_lobbies(id) on delete cascade,
  user_id uuid not null references auth.users(id) on delete cascade,
  display_name text not null default 'Driver' check (char_length(display_name) between 1 and 14),
  map_id smallint not null default 0 check (map_id between 0 and 7),
  vehicle_id smallint not null default 0 check (vehicle_id between 0 and 9),
  in_garage boolean not null default true,
  last_seen timestamptz not null default now(),
  unique (lobby_id, user_id)
);

create index if not exists sd_lobbies_updated_idx on public.sd_lobbies (updated_at desc);
create index if not exists sd_lobby_players_lobby_seen_idx on public.sd_lobby_players (lobby_id, last_seen desc);

alter table public.sd_lobbies enable row level security;
alter table public.sd_lobby_players enable row level security;

drop policy if exists "Anyone can discover active Sideways Drift lobbies" on public.sd_lobbies;
create policy "Anyone can discover active Sideways Drift lobbies"
  on public.sd_lobbies for select to anon, authenticated using (true);

drop policy if exists "Signed-in players can create their own lobbies" on public.sd_lobbies;
create policy "Signed-in players can create their own lobbies"
  on public.sd_lobbies for insert to authenticated with check (owner_id = (select auth.uid()));

drop policy if exists "Lobby owners can update their lobbies" on public.sd_lobbies;
create policy "Lobby owners can update their lobbies"
  on public.sd_lobbies for update to authenticated
  using (owner_id = (select auth.uid())) with check (owner_id = (select auth.uid()));

drop policy if exists "Lobby owners can delete their lobbies" on public.sd_lobbies;
create policy "Lobby owners can delete their lobbies"
  on public.sd_lobbies for delete to authenticated using (owner_id = (select auth.uid()));

drop policy if exists "Players can view lobby rosters" on public.sd_lobby_players;
create policy "Players can view lobby rosters"
  on public.sd_lobby_players for select to anon, authenticated using (true);

drop policy if exists "Players can add their own roster entry" on public.sd_lobby_players;
create policy "Players can add their own roster entry"
  on public.sd_lobby_players for insert to authenticated
  with check (user_id = (select auth.uid()));

drop policy if exists "Players can update their own roster entry" on public.sd_lobby_players;
create policy "Players can update their own roster entry"
  on public.sd_lobby_players for update to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

drop policy if exists "Players can remove their own roster entry" on public.sd_lobby_players;
create policy "Players can remove their own roster entry"
  on public.sd_lobby_players for delete to authenticated using (user_id = (select auth.uid()));

do $$
begin
  if not exists (select 1 from pg_publication_tables where pubname = 'supabase_realtime' and schemaname = 'public' and tablename = 'sd_lobbies') then
    alter publication supabase_realtime add table public.sd_lobbies;
  end if;
  if not exists (select 1 from pg_publication_tables where pubname = 'supabase_realtime' and schemaname = 'public' and tablename = 'sd_lobby_players') then
    alter publication supabase_realtime add table public.sd_lobby_players;
  end if;
end $$;
