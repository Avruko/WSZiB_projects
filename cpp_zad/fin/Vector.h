#pragma once
#include <iostream>
#include <cmath>

class CVec2 {
public:
    // Konstruktory
    CVec2(double x1 = 0, double x2 = 0);
    CVec2(const CVec2& v);

    // Operatory
    CVec2& operator=(const CVec2& v);     // =
    CVec2 operator+(const CVec2& v) const;  // +
    CVec2& operator+=(const CVec2& v);    // +=
    CVec2 operator*(double scalar) const; // *
    CVec2& operator*=(double scalar);     // *=
    double operator*(const CVec2& v) const; // skalar



    // Set
    void SetX1(double x1);
    void SetX2(double x2);
    void SetVec(double x1, double x2);
    void SetVec(const CVec2& v);

    // Get
    double GetX1() const;
    double GetX2() const;

    // Len
    double VecLen() const;

    // I/O
    friend std::istream& operator>>(std::istream& in, CVec2& v);
    friend std::ostream& operator<<(std::ostream& out, const CVec2& v);

private:
    double x1, x2;
};


//INLINE -----------------------------

// Set
inline void CVec2::SetX1(double x1) { this->x1 = x1; }
inline void CVec2::SetX2(double x2) { this->x2 = x2; }
inline void CVec2::SetVec(double x1, double x2) { this->x1 = x1; this->x2 = x2; }
inline void CVec2::SetVec(const CVec2& v) { x1 = v.x1; x2 = v.x2; }

// Get
inline double CVec2::GetX1() const { return x1; }
inline double CVec2::GetX2() const { return x2; }
