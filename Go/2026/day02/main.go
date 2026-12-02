package main

import (
	"fmt"
	"strings"

	"github.com/TomWatson6/AdventOfCode/Go/2026/util"
)

const colours = "roygbv"

func main() {
	input, err := util.ReadFile("input.txt")
	if err != nil {
		panic(err)
	}
	input = strings.Replace(input, "\n", "", -1)

	p1 := part1(input)
	fmt.Printf("Part 1: %d\n", p1)

	p2 := part2(input)
	fmt.Printf("Part 2: %d\n", p2)
}

func part1(seq string) int {
	total := 0
	ptr := 0

	for i := range seq {
		moves := 0

		for {
			ptr = (ptr + 1) % len(colours)
			moves += 1
			if colours[ptr] == seq[i] {
				total += moves
				break
			}
		}
	}

	return total
}

func part2(seq string) int {
	counts := map[rune]int{}

	for _, s := range seq {
		if _, ok := counts[s]; !ok {
			counts[s] = 0
		}

		counts[s] += 1
	}

	optimal := "rvbgyo"
	total := 0
	ptr := 0

	for _, o := range optimal {
		dist := 6
		// i := slices.Index([]rune(optimal), o)
		cols := []rune(colours)

		if cols[ptr] != o {
			dist = 1

			for {
				ptr = (ptr + 1) % len(colours)
				if cols[ptr] == o {
					break
				}
				dist += 1
			}
		}

		total += (counts[o]-1)*6 + dist
	}

	return total
}
