# CONTRACT.md (Short Teaching Template)

## Architecture Mapping
For each functionality, map responsibilities to components.

### Functionality A Mapping: Player Session and Bankroll
- `interface` responsibilities: collect create/load/resume commands, collect player name or ID, display bankroll, stats, and main menu
- `engine` responsibilities: validate session input, decide whether to create or load a profile, apply default starting bankroll rules, and format profile data for the interface
- `storage` responsibilities: create player records, retrieve player records by ID/name, store bankroll, store stats, and report missing or duplicate records

### Functionality B Mapping: Place Bet and Start Round
- `interface` responsibilities: collect bet amount and deal command, display rejected-bet messages, display the initial dealt cards and player action menu
- `engine` responsibilities: validate bet amount against bankroll, reserve the wager, initialize deck and round state, deal cards, calculate totals, and detect immediate blackjack
- `storage` responsibilities: read current bankroll, save active round state, reserve wager amount, and prevent duplicate unfinished rounds for the same player

### Functionality C Mapping: Player Decisions During Round
- `interface` responsibilities: collect player commands, display updated hands/totals, display current wager, and prompt again when the round remains active
- `engine` responsibilities: load active round, validate available actions, apply hit/stand/double logic, recalculate totals, detect busts, and update round status
- `storage` responsibilities: retrieve active round, update player hand, update deck, update wager after double, and save round status after each action

### Functionality D Mapping: Dealer Resolution, Payout, and Game History
- `interface` responsibilities: display dealer drawing results, final result, payout, updated bankroll, history summary, and replay/exit prompt
- `engine` responsibilities: run dealer rules, compare hands, calculate payouts, update win/loss/push statistics, close the active round, and decide whether the player can continue betting
- `storage` responsibilities: persist final round result, update bankroll, clear or close active round, append game history, and save updated player statistics

## Interface Contracts

### Functionality A: Player Session and Bankroll

#### `interface -> engine`
- Function(s): `load_or_create_player(action: str, player_name: str, starting_bankroll: int | None = None) -> response_payload`
- Input payload: `{"action": "create", "player_name": "Sam", "starting_bankroll": 500}` or `{"action": "load", "player_name": "Sam"}`
- Return payload/status:
  - Success: `{"status": "success", "data": {"player_id": "player_123", "player_name": "Sam", "bankroll": 500, "stats": {"wins": 0, "losses": 0, "pushes": 0}}}`
- Failure statuses:
  - `{"status": "empty_input", "message": "Enter a player name."}`
  - `{"status": "invalid_bankroll", "message": "Starting bankroll must be positive."}`
  - `{"status": "not_found", "message": "Player profile was not found."}`
  - `{"status": "storage_error", "message": "Could not load or save player profile."}`

#### `engine -> storage`
- Function(s): `get_player(player_name: str) -> response_payload`; `create_player(player_record: player_record) -> response_payload`
- Input payload: `{"player_name": "Sam"}` or `{"player_name": "Sam", "bankroll": 500, "stats": {"wins": 0, "losses": 0, "pushes": 0}}`
- Return payload/status:
  - Success: `{"status": "success", "data": {"player_id": "player_123", "player_name": "Sam", "bankroll": 500, "stats": {"wins": 0, "losses": 0, "pushes": 0}}}`
- Failure statuses:
  - `{"status": "not_found", "message": "Player profile was not found."}`
  - `{"status": "exists", "message": "Player profile already exists."}`
  - `{"status": "storage_error", "message": "Could not access player storage."}`

### Functionality B: Place Bet and Start Round

#### `interface -> engine`
- Function(s): `start_round(player_id: str, bet_amount: int) -> response_payload`
- Input payload: `{"player_id": "player_123", "bet_amount": 50}`
- Return payload/status:
  - Success: `{"status": "success", "data": {"round_id": "round_456", "bet_amount": 50, "bankroll": 450, "player_hand": ["A", "K"], "player_total": 17, "dealer_visible_card": "9", "round_status": "player_turn"}}`
  - Blackjack: `{"status": "blackjack", "data": {"round_id": "round_456", "bet_amount": 50, "player_total": 21, "round_status": "settlement_ready"}}`
- Failure statuses:
  - `{"status": "empty_input", "message": "Enter a bet amount."}`
  - `{"status": "invalid_bet", "message": "Bet must be a positive whole number."}`
  - `{"status": "insufficient_funds", "message": "Bet exceeds available bankroll."}`
  - `{"status": "active_round_exists", "message": "Resume the unfinished round first."}`
  - `{"status": "storage_error", "message": "Could not save new round."}`

#### `engine -> storage`
- Function(s): `get_bankroll(player_id: str) -> response_payload`; `create_round(round_record: round_record) -> response_payload`; `update_bankroll(player_id: str, bankroll: int) -> response_payload`
- Input payload: `{"player_id": "player_123"}`; `{"round_id": "round_456", "player_id": "player_123", "bet_amount": 50, "deck": [...], "player_hand": ["A", "K"], "dealer_hand": ["9", "7"], "status": "player_turn"}`; `{"player_id": "player_123", "bankroll": 450}`
- Return payload/status:
  - Success: `{"status": "success", "data": {"round_id": "round_456", "bankroll": 450}}`
- Failure statuses:
  - `{"status": "not_found", "message": "Player profile was not found."}`
  - `{"status": "active_round_exists", "message": "Unfinished round already exists."}`
  - `{"status": "storage_error", "message": "Could not persist round or bankroll."}`

### Functionality C: Player Decisions During Round

#### `interface -> engine`
- Function(s): `handle_player_action(round_id: str, action: str) -> response_payload`
- Input payload: `{"round_id": "round_456", "action": "hit"}`, `{"round_id": "round_456", "action": "stand"}`, or `{"round_id": "round_456", "action": "double"}`
- Return payload/status:
  - Success: `{"status": "success", "data": {"round_id": "round_456", "player_hand": ["10", "6", "3"], "player_total": 19, "bet_amount": 50, "available_actions": ["hit", "stand"], "round_status": "player_turn"}}`
  - Dealer turn: `{"status": "dealer_turn", "data": {"round_id": "round_456", "player_total": 19, "bet_amount": 50}}`
  - Bust: `{"status": "bust", "data": {"round_id": "round_456", "player_hand": ["10", "8", "7"], "player_total": 25, "round_status": "settlement_ready"}}`
  - Double: `{"status": "dealer_turn", "data": {"round_id": "round_456", "player_hand": ["9", "2", "8"], "player_total": 19, "bet_amount": 100, "round_status": "dealer_turn"}}`
- Failure statuses:
  - `{"status": "invalid_action", "message": "Enter hit, stand, or double."}`
  - `{"status": "empty_input", "message": "Choose an action."}`
  - `{"status": "invalid_state", "message": "Round is not waiting for a player action."}`
  - `{"status": "insufficient_funds", "message": "Not enough bankroll to double."}`
  - `{"status": "storage_error", "message": "Could not update round."}`

#### `engine -> storage`
- Function(s): `get_round(round_id: str) -> response_payload`; `update_round(round_record: round_record) -> response_payload`; `update_bankroll(player_id: str, bankroll: int) -> response_payload`
- Input payload: `{"round_id": "round_456"}`; updated round data with deck, hands, totals, bet amount, and status; updated bankroll after doubling
- Return payload/status:
  - Success: `{"status": "success", "data": {"round_id": "round_456", "round_status": "player_turn", "bankroll": 400}}`
- Failure statuses:
  - `{"status": "not_found", "message": "Round was not found."}`
  - `{"status": "invalid_state", "message": "Round cannot be updated from its current state."}`
  - `{"status": "storage_error", "message": "Could not save round state."}`

### Functionality D: Dealer Resolution, Payout, and Game History

#### `interface -> engine`
- Function(s): `settle_round(round_id: str) -> response_payload`
- Input payload: `{"round_id": "round_456"}`
- Return payload/status:
  - Win: `{"status": "win", "data": {"round_id": "round_456", "player_total": 20, "dealer_total": 24, "payout": 100, "bankroll": 550, "result": "dealer_bust"}}`
  - Blackjack: `{"status": "blackjack", "data": {"round_id": "round_456", "payout": 125, "bankroll": 575, "result": "blackjack_payout"}}`
  - Loss: `{"status": "lose", "data": {"round_id": "round_456", "player_total": 18, "dealer_total": 20, "payout": 0, "bankroll": 450}}`
  - Push: `{"status": "push", "data": {"round_id": "round_456", "player_total": 19, "dealer_total": 19, "payout": 50, "bankroll": 500}}`
- Failure statuses:
  - `{"status": "invalid_state", "message": "Round is not ready for settlement."}`
  - `{"status": "not_found", "message": "Round was not found."}`
  - `{"status": "storage_error", "message": "Could not save final result."}`
  - `{"status": "bankrupt", "message": "Bankroll is zero. Add funds or reset to continue."}`

#### `engine -> storage`
- Function(s): `get_round(round_id: str) -> response_payload`; `save_round_result(result_record: result_record) -> response_payload`; `update_bankroll(player_id: str, bankroll: int) -> response_payload`; `update_player_stats(player_id: str, stats: stats_record) -> response_payload`
- Input payload: `{"round_id": "round_456"}`; `{"round_id": "round_456", "player_id": "player_123", "result": "win", "bet_amount": 50, "payout": 100, "dealer_hand": ["10", "6", "8"], "player_total": 20, "dealer_total": 24}`; `{"player_id": "player_123", "bankroll": 550}`; `{"player_id": "player_123", "stats": {"wins": 4, "losses": 2, "pushes": 1}}`
- Return payload/status:
  - Success: `{"status": "success", "data": {"round_id": "round_456", "bankroll": 550, "stats": {"wins": 4, "losses": 2, "pushes": 1}}}`
- Failure statuses:
  - `{"status": "not_found", "message": "Round or player profile was not found."}`
  - `{"status": "invalid_state", "message": "Round result was already saved."}`
  - `{"status": "storage_error", "message": "Could not persist result, bankroll, or stats."}`
