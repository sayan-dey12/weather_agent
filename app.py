from agent import WeatherAgent


def main():

    agent = WeatherAgent()

    print()

    print("Weather Agent Started")

    print()

    while True:

        try:

            user = input("You >> ")

            if user.lower() == "exit":

                break

            answer = agent.chat(user)

            print()

            print("🤖", answer)

            print()

        except KeyboardInterrupt:

            break

        except Exception as e:

            print()

            print(e)

            print()


if __name__ == "__main__":

    main()