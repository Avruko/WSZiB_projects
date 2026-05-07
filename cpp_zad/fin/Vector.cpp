#include "Vector.h"


CVec2::CVec2(double x1, double x2) : x1(x1), x2(x2) {}
CVec2::CVec2(const CVec2& v) : x1(v.x1), x2(v.x2) {}


// operatory

CVec2& CVec2::operator=(const CVec2& v) {
    if (this != &v) {
        x1 = v.x1;
        x2 = v.x2;
    }
    return *this;
}

CVec2 CVec2::operator+(const CVec2& v) const {
    return CVec2(x1 + v.x1, x2 + v.x2);
}

CVec2& CVec2::operator+=(const CVec2& v) {
    x1 += v.x1;
    x2 += v.x2;
    return *this;
}

CVec2 CVec2::operator*(double scalar) const {
    return CVec2(x1 * scalar, x2 * scalar);
}

CVec2& CVec2::operator*=(double scalar) {
    x1 *= scalar;
    x2 *= scalar;
    return *this;
}

double CVec2::operator*(const CVec2& v) const {
    return x1 * v.x1 + x2 * v.x2;
}

// Len
double CVec2::VecLen() const {
    return std::sqrt(x1 * x1 + x2 * x2);
}

// I/O
std::istream& operator>>(std::istream& in, CVec2& v) {
    in >> v.x1 >> v.x2;
    return in;
}

std::ostream& operator<<(std::ostream& out, const CVec2& v) {
    out << "[" << v.x1 << ", " << v.x2 << "]";
    return out;
}
