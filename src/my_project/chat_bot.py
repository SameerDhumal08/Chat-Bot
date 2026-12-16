def bot(message):
    answers = 'bot: I am a bot, how can I help you?'
    return answers

def main():
    user_input = input('ask me anything: ')
    print(bot(user_input))

if __name__ == "__main__":
    main()