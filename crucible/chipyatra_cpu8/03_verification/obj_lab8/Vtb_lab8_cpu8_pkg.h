// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vtb_lab8.h for the primary calling header

#ifndef VERILATED_VTB_LAB8_CPU8_PKG_H_
#define VERILATED_VTB_LAB8_CPU8_PKG_H_  // guard

#include "verilated.h"
#include "verilated_timing.h"
#include "verilated_random.h"


class Vtb_lab8__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vtb_lab8_cpu8_pkg final {
  public:

    // INTERNAL VARIABLES
    Vtb_lab8__Syms* vlSymsp;
    const char* vlNamep;

    // CONSTRUCTORS
    Vtb_lab8_cpu8_pkg();
    ~Vtb_lab8_cpu8_pkg();
    void ctor(Vtb_lab8__Syms* symsp, const char* namep);
    void dtor();
    VL_UNCOPYABLE(Vtb_lab8_cpu8_pkg);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


#endif  // guard
