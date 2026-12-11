// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_lab8.h for the primary calling header

#include "Vtb_lab8__pch.h"


Vtb_lab8_cpu8_pkg::Vtb_lab8_cpu8_pkg() = default;
Vtb_lab8_cpu8_pkg::~Vtb_lab8_cpu8_pkg() = default;

void Vtb_lab8_cpu8_pkg::ctor(Vtb_lab8__Syms* symsp, const char* namep) {
    vlSymsp = symsp;
    vlNamep = strdup(Verilated::catName(vlSymsp->name(), namep));
    // Reset structure values
}

void Vtb_lab8_cpu8_pkg::__Vconfigure(bool first) {
    (void)first;  // Prevent unused variable warning
}

void Vtb_lab8_cpu8_pkg::dtor() {
    VL_DO_DANGLING(std::free(const_cast<char*>(vlNamep)), vlNamep);
}
