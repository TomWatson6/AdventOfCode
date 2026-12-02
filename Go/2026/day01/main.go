package main

import (
	"fmt"

	"github.com/TomWatson6/AdventOfCode/Go/2026/util"
)

func main() {
	input, err := util.ReadNumbers("input.txt")
	if err != nil {
		panic(err)
	}

	p1, err := part1(input)
	fmt.Printf("Part 1: %d\n", p1)
}

func part1(ids []int) (int, error) {
	counts := map[int]int{}

	for _, id := range ids {
		if _, ok := counts[id]; !ok {
			counts[id] = 0
		}

		counts[id] += 1
	}

	fmt.Printf("Counts: %v\n", counts)

	return 0, nil
}
