# FUNCTIONALITY.md

### Functionality A: Player Session and Bankroll
- Input:
  - UI button to create, load, or resume a player profile
  - Player name or saved player ID
  - Optional starting bankroll for a new player
- Output:
  - Loaded player profile, current bankroll, saved statistics, and main game menu
- Success:
  - Creates a new stored player profile or loads an existing profile from storage
  - Shows bankroll available for gambling before a round begins
- Failure/Edge Cases:
  - Unknown player ID -> prompt user to create a new profile or try again
  - Empty name or player ID -> prompt user to enter a valid value
  - Invalid starting bankroll -> prompt user to enter a positive amount
  - Storage unavailable -> show error and prevent starting a gambling session

### Functionality B: Place Bet and Start Round
- Input:
  - Bet amount entered into form
  - Menu command to deal a new round
- Output:
  - Confirmed wager, initial player hand, dealer visible card, player total, and action prompt
- Success:
  - Bet is validated against the stored bankroll
  - Bet is reserved for the active round
  - Deck is prepared, cards are dealt, and round state is saved
- Failure/Edge Cases:
  - Empty bet input -> prompt user to enter a bet amount
  - Non-numeric or negative bet -> return validation error
  - Bet greater than bankroll -> reject bet and show available bankroll
  - Active unfinished round already exists -> resume existing round instead of creating a duplicate

### Functionality C: Player Decisions During Round
- Input:
  - UI buttons such as `hit`, `stand`, `double`, or short versions like `h`, `s`, `d`
  - Optional value choice if a special card rule requires player selection
- Output:
  - Updated hand, total, remaining available actions, current bet, and next prompt or round transition
- Success:
  - Valid action is applied to the saved active round
  - `hit` deals one card and updates the player total
  - `stand` ends the player's turn and moves to dealer resolution
  - `double` doubles the wager if bankroll allows, deals one card, and ends the player's turn
- Failure/Edge Cases:
  - Unknown command -> prompt user to enter a valid action
  - Empty input -> prompt user to choose an action
  - Double requested without enough bankroll -> reject action and keep turn active
  - Player total exceeds 21 -> mark player as busted and move to settlement

### Functionality D: Dealer Resolution, Payout, and Game History
- Input:
  - Saved active round state after player stands, doubles, gets blackjack, or busts
- Output:
  - Dealer final hand, final totals, result (`win`, `lose`, `blackjack`, `push`, or `bust`), payout, updated bankroll, and replay prompt
- Success:
  - Dealer draws according to blackjack rules
  - Result is calculated using the wager and payout rules
  - Bankroll and game history are saved to storage
  - Active round is marked complete
- Failure/Edge Cases:
  - Player already busted -> skip dealer drawing and settle as player loss
  - Dealer busts -> settle as player win
  - Equal totals -> return push and refund wager
  - Bankroll reaches zero -> prevent next bet until player resets or adds funds
  - Storage write fails -> show warning that result could not be saved