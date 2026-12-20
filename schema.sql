-- FDAIPM · Bahrain telecom operator · Neondb schema (simulated client deployment)
create table if not exists care_queue (
  ticket_id text primary key,
  customer_id text not null,
  opened_at timestamptz not null default now(),
  intent text,
  status text default 'open'
);

create table if not exists risk_scores (
  customer_id text primary key,
  score numeric(5,4) not null,
  band text not null check (band in ('low','watch','high')),
  reason_codes text[] not null,
  action text not null check (action in ('hold','offer','escalate')),
  model_version text not null,
  scored_at timestamptz not null default now()
);

create table if not exists agent_outcomes (
  ticket_id text references care_queue(ticket_id),
  customer_id text references risk_scores(customer_id),
  agent_choice text not null,
  accepted boolean not null,
  saved_30d boolean,
  closed_at timestamptz default now()
);
