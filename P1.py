import p1_random as p1
#Noah Tissue
rng = p1.P1Random()


game_num = 0
games_played = 0
player_win = 0
dealer_win = 0
game_ties = 0

in_progress = True

while in_progress:
    #New game loop

    hand = 0
    game_num += 1
    print(f'START GAME #{game_num}\n')
    card = rng.next_int(13) + 1 #[0-12] +1
    if card == 1:
        print(f'Your card is a ACE!')
        hand = 1
    elif card < 10:
        hand = card
        print(f'Your card is a {card}!')
    elif card == 10:
        print(f'Your card is a JACK!')
        hand = 10
    elif card == 11:
        print(f'Your card is a QUEEN!')
        hand = 10
    elif card >= 12:
        print(f'Your card is a KING!')
        hand = 10
    print(f'Your hand is: {hand}')
    while True:
        choice = input ('''
1. Get another card
2. Hold hand
3. Print statistics
4. Exit

Choose an option: ''')
        print()
        if choice == '1':
            card = rng.next_int(13) + 1
            if card == 1:
                hand += 1
                print(f'Your card is a ACE!')
                print(f'Your hand is: {hand}')
            elif 2<=card<=10:
                hand += card
                print(f'Your card is a {card}!')
                print(f'Your hand is: {hand}')
            elif card == 11:
                hand += 10
                print(f'Your card is a JACK!')
                print(f'Your hand is: {hand}')
            elif card == 12:
                hand += 10
                print(f'Your card is a QUEEN!')
                print(f'Your hand is: {hand}')
            elif card == 13:
                hand += 10
                print(f'Your card is a KING!')
                print(f'Your hand is: {hand}')
            if hand == 21:
                player_win += 1
                print('BLACKJACK! You win!')
                games_played += 1
                break
            if hand > 21:
                dealer_win += 1
                print('You exceeded 21! You lose.')
                games_played += 1
                break
        elif choice == '2':
            #dealer move
            dealer_hand = rng.next_int(11) + 16
            print(f'Dealer\'s hand: {dealer_hand}')
            print(f'Your hand is: {hand}')
            if dealer_hand == 21:
                dealer_win += 1
                print("Dealer wins!")
                games_played += 1
                break
            elif dealer_hand > 21:
                player_win += 1
                print('You win!')
                games_played += 1
                break
            elif hand == dealer_hand:
                game_ties += 1
                print('It\'s a tie! No one wins!')
                games_played += 1
                break
            elif hand < dealer_hand:
                dealer_win += 1
                print('Dealer wins!')
                games_played += 1
                break
            elif dealer_hand < hand:
                player_win += 1
                print('You win!')
                games_played += 1
                break
        elif choice == '3':
            print(f'Number of Player wins: {player_win}')
            print(f'Number of Dealer wins: {dealer_win}')
            print(f'Number of tie games: {game_ties}')
            print(f'Total # of games played is: {games_played}')
            print(f'Percentage of Player wins: {(player_win / games_played * 100):.1f}%')
        elif choice == '4':
            in_progress = False
            break
        else:
            print('Invalid input!')
            print('Please enter an integer value between 1 and 4.')
