random.o: random.cpp
	g++ -c $^ -o random.o

main.o: main.cpp
	g++ -c $^ -o main.o

main: main.o random.o
	g++ $^ -o main

clean:
	rm -f *.o main

run: main
	./main

autotest: main
	echo "100000" | ./main
	echo "200000" | ./main
	echo "500000" | ./main

.PHONY: clean run autotest