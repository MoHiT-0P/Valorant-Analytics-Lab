# Data Dictionary

## Matches

| Column | Type | Description |
|----------|------|-------------|
| match_id | INTEGER | Unique match identifier |
| tournament_id | INTEGER | References Tournament table |
| team1_id | INTEGER | First team |
| team2_id | INTEGER | Second team |
| winner_team_id | INTEGER | Winning team |
| score1 | INTEGER | Maps won by Team 1 |
| score2 | INTEGER | Maps won by Team 2 |
| stage | TEXT | Swiss Stage / Playoffs |
| round | TEXT | Tournament round |
| match_datetime | DATETIME | Scheduled match time |
| match_url | TEXT | Original VLR URL |