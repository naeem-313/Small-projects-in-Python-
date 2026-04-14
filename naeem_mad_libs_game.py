import time
import os


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def slow_print(text, delay=0.03):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


def get_input(prompt):
    return input(f"  👉 {prompt}: ").strip() or "something"


def divider(char="=", length=55):
    print(char * length)


def main():
    clear()
    divider("=")
    print("  TECH STARTUP PITCH - Mad Libs Edition")
    divider("=")
    print("  Fill in the blanks. Your pitch will be revealed")
    print("  at the end. No peeking at the story! 😄")
    divider()
    input("\n  Press Enter to begin...\n")

    print("\n  STEP 1 of 3 - Tell us about your startup\n")
    company_name = get_input("Your startup name (made-up company)")
    noun = get_input("A random noun (e.g. banana, rocket, sock)")
    adjective1 = get_input("An adjective (e.g. blazing, invisible, fluffy)")
    industry = get_input("An industry (e.g. healthcare, agriculture, pizza)")
    big_problem = get_input(
        "A dramatic world problem (e.g. loneliness, bad Wi-Fi)")

    print("\n  STEP 2 of 3 - Your solution & team\n")
    verb = get_input("A verb (e.g. disrupt, vaporize, gamify)")
    technology = get_input(
        "A cool-sounding technology (e.g. blockchain, AI, magnets)")
    team_size = get_input("Number of people on your team")
    celebrity = get_input("A famous person (real or fictional)")
    superpower = get_input(
        "A superpower your team has (e.g. reading minds, napping)")

    print("\n  STEP 3 of 3 - The numbers\n")
    number1 = get_input("A huge number (e.g. 4 billion, 99 million)")
    percentage = get_input("A percentage (e.g. 300%, 47%)")
    amount_raised = get_input("Amount you want to raise (e.g. $10M, $500K)")
    emotion = get_input("An emotion (e.g. euphoria, mild panic, confusion)")
    adjective2 = get_input(
        "Another adjective (e.g. disruptive, synergistic, damp)")

    # === REVEAL ===
    clear()
    divider("=")
    print("  YOUR OFFICIAL STARTUP PITCH")
    divider("=")
    time.sleep(0.5)

    pitch = f"""
Good morning, visionaries, thought leaders, and anyone
who wandered in looking for the bathroom.
 
My name is CEO of {company_name.upper()}, and today I am here
to tell you about the most {adjective1} idea since sliced {noun}.
 
The world is facing a crisis: {big_problem}. Every single day,
{number1} people suffer because nobody had the courage to
{verb} the {industry} industry — until NOW.
 
At {company_name}, we use cutting-edge {technology} to completely
{verb} the way humans experience {big_problem}. Our proprietary
algorithm is {percentage} more {adjective2} than anything on the market.
How? Frankly, we can't explain it. That's what makes it {adjective2}.
 
Our team of {team_size} world-class geniuses — hand-picked by
{celebrity} themselves — share one unique superpower:
{superpower}. Yes. You heard that right.
 
We are not just building a product. We are building a MOVEMENT.
A {adjective1}, {adjective2} movement powered by {technology}
and fueled purely by {emotion}.
 
We are seeking {amount_raised} in seed funding. In return,
we offer you the chance to be part of something so {adjective2},
future generations will speak of it with {emotion}.
 
Thank you. We do not take questions.
 
  — {company_name}: "{verb.capitalize()} the {noun}."™
"""

    slow_print(pitch, delay=0.018)
    divider("=")
    print("  🎉 Pitch complete! Go disrupt something.")
    divider("=")
    print()


if __name__ == "__main__":
    main()
