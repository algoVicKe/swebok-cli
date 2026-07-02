# main.py
from knowledge_base import knowledge_base
from display import display_knowledge_base

def main():
    try:
        display_knowledge_base(knowledge_base)
    except Exception as e:
        print(f"An unexpected error occured: {e}")

if __name__== "__main__":
    main()
