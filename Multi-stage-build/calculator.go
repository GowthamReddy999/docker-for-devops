package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	fmt.Println("Hi Gowtham Reddy, I am a Calculator App!")

	for {
		reader := bufio.NewReader(os.Stdin)

		fmt.Print("Enter calculation (Example: 2 + 3) or type exit: ")

		text, _ := reader.ReadString('\n')
		text = strings.TrimSpace(text)

		if text == "exit" {
			fmt.Println("Thank you for using the Calculator!")
			break
		}

		parts := strings.Split(text, " ")

		if len(parts) != 3 {
			fmt.Println("Invalid input!")
			continue
		}

		left, err := strconv.Atoi(parts[0])
		if err != nil {
			fmt.Println("Invalid number!")
			continue
		}

		right, err := strconv.Atoi(parts[2])
		if err != nil {
			fmt.Println("Invalid number!")
			continue
		}

		var result int

		switch parts[1] {

		case "+":
			result = left + right

		case "-":
			result = left - right

		case "*":
			result = left * right

		case "/":
			result = left / right

		default:
			fmt.Println("Invalid operator!")
			continue
		}

		fmt.Printf("Result = %d\n", result)
	}
}