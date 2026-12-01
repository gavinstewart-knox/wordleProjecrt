class Game:

    
    def setupGame(self):
        self.application_data = {
            'possible_words': [],
            'player_guesses': [],
            'secret_word': '',
            'guesses_remaining': 6,
            'game_status': [
                ['gray','gray','gray','gray','gray'],
                ['gray','gray','gray','gray','gray'],
                ['gray','gray','gray','gray','gray'],
                ['gray','gray','gray','gray','gray'],
                ['gray','gray','gray','gray','gray'],
                ['gray','gray','gray','gray','gray'],
            ]
        }
