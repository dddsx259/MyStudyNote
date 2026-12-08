gcd.o:gcd.cpp
	g++ -c gcd.cpp -o gcd.o

lcm.o: lcm.cpp gcd.cpp
	g++ -c lcm.cpp -o lcm.o

calc.o: calc.cpp
	g++ -c calc.cpp -o calc.o

calc: gcd.o lcm.o calc.o 
	g++ $^ -o calc

clean:
	rm -f *.o calc

.PHONY: clean