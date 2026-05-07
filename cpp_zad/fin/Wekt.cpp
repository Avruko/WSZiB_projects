#include <iostream>
#include "Vector.h"


int main() {
    
    CVec2 v1(1, 2);
    CVec2 v2;

    std::cout << "Podaj wspolrzedne wektora (x1 x2): ";
    std::cin >> v2;

    // Obliczenie sumy
    CVec2 sum = v1 + v2;
    std::cout << "Suma wektorow: " << sum << "\n";

    // Iloczyn skalarny
    double skl = v1 * v2;
    std::cout << "Iloczyn skalarny wektorow: " << skl << "\n";

    // Mno¿enie przez -2
    CVec2 mn = v2 * -2;
    std::cout << "v2 pomnozony przez -2: " << mn << "\n";

    // D³ugoœæ wektora
    double length = sum.VecLen();
    std::cout << "Dlugosc wektora: " << length << "\n";

    return 0;
}