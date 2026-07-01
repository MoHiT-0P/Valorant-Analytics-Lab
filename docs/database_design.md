# Database Design

## Project

**Valorant Analytics Lab**

An end-to-end analytics platform for professional Valorant tournaments.

---

# Database Architecture

Tournament
│
├── Matches
│      │
│      ├── Maps
│      │      │
│      │      └── Player Stats
│      │
│      └── Teams
│
└── Players

---

# Tables

## Tournament

Primary Key:
- tournament_id

Purpose:
Stores tournament-level information.

Columns

- tournament_id
- tournament_name
- location
- start_date
- end_date
- prize_pool
- winner_team_id

---

## Teams

Primary Key:
- team_id

Purpose:
Stores participating teams.

Columns

- team_id
- team_name
- region
- country

---

## Players

Primary Key:
- player_id

Foreign Keys:
- team_id

Purpose:
Stores player information.

Columns

- player_id
- player_name
- team_id

---

## Matches

Primary Key:
- match_id

Foreign Keys:
- tournament_id
- team1_id
- team2_id
- winner_team_id

Purpose:
Stores one row per match.

Columns

- match_id
- tournament_id
- team1_id
- team2_id
- winner_team_id
- score1
- score2
- stage
- round
- match_datetime
- match_url

---

## Maps

Primary Key:
- map_id

Foreign Keys:
- match_id
- winner_team_id

Purpose:
Stores map-level information.

Columns

- map_id
- match_id
- map_name
- team1_score
- team2_score
- winner_team_id
- attack_rounds_team1
- defense_rounds_team1
- attack_rounds_team2
- defense_rounds_team2
- total_rounds

---

## Player Stats

Primary Key:
- player_stat_id

Foreign Keys:
- player_id
- team_id
- map_id

Purpose:
Stores player performance for each map.

Columns

- player_stat_id
- map_id
- player_id
- team_id
- agent
- rating
- ACS
- ADR
- KAST
- kills
- deaths
- assists
- first_kills
- first_deaths
- headshot_percent