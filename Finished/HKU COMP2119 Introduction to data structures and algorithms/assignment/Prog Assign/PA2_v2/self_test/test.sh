#!/bin/bash

RED='\033[0;31m'
GREEN='\033[0;32m'
NC='\033[0m' 
YELLOW='\033[1;33m'

run_test() {
    echo ""
    echo "---------------Task $task---------------"

    # Produce the executable
    g++ "$file_name.cpp" -o "$file_name"

    local folder_name="Task$task"
    local test_files=$(find "$folder_name" -name "$task-*.in" | sort -V)
    local total_tests=0
    local passed_tests=0
    
    for input_file in $test_files; do
        total_tests=$((total_tests + 1))
        
        # Extract test number from filename
        test_num=$(basename "$input_file" .in | sed "s/$task-//")
        
        # Get corresponding output file
        output_file="Task$task/$task-${test_num}.out"
        
        if [ ! -f "$output_file" ]; then
            echo "Missing output file for test $test_num: $output_file"
            continue
        fi
        
        # Read input and expected output, then start the test
        echo "Test Case $test_num: $(basename "$input_file")"
        "./$file_name" < "$input_file" >/dev/null 2>&1

        start_time1=$(date +%s.%N)
        result=$("./$file_name" < $input_file)
        expected=$(cat "$output_file")
        end_time1=$(date +%s.%N)
        elapsed1=$(awk "BEGIN {print ($end_time1 - $start_time1)}")
        
        # Check if the output is correct
        if [ "$result" = "$expected" ] && (( $(awk "BEGIN {print ($elapsed1 <= 0.5)}") )); then
            status="${GREEN}✓ PASS${NC}"
            passed_tests=$((passed_tests + 1))
        else
            status="${RED}✗ FAIL${NC}"
        fi
        
        echo -e "Status: $status"
        echo -e "Expected Output: $expected"
        echo -e "Your Output: $result"
        echo "Execution Time: ${elapsed1} seconds"
        echo "----------------------------------------"
    done
    
    # Print summary
    echo ""
    echo "============ TEST SUMMARY =============="
    echo -e "Total Tests: $total_tests"
    echo -e "Passed: ${GREEN}$passed_tests${NC}"
    echo -e "Failed: ${RED}$((total_tests - passed_tests))${NC}"
    
    if [ $passed_tests -eq $total_tests ]; then
        echo -e "${GREEN}All tests passed! 🎉${NC}"
    else
        echo -e "${RED}Some tests failed! ❌${NC}"
    fi
}

# Run tests from files
file_name=$(basename "${1#./}" .cpp)
echo "$file_name"
task=$2

run_test
rm "$file_name"