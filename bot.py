from guard import inspect

def main():
    print('PromptGuard | Local prompt safety assistant')
    print('Paste a single-line prompt for inspection. Type /exit to quit.')
    while True:
        try:
            text = input('\nYou: ')
        except (EOFError, KeyboardInterrupt):
            break
        if text == '/exit':
            break
        cleaned, findings = inspect(text)
        if findings:
            print('Bot: Potential sensitive data detected:', ', '.join(f'{name} ({n})' for name, n in findings))
        else:
            print('Bot: No matching patterns found. Review before sharing.')
        print('Suggested prompt:', cleaned)

if __name__ == '__main__':
    main()
