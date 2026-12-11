// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_lab8.h for the primary calling header

#include "Vtb_lab8__pch.h"

void Vtb_lab8_tb_lab8___ctor_var_reset(Vtb_lab8_tb_lab8* vlSelf);

Vtb_lab8_tb_lab8::Vtb_lab8_tb_lab8() = default;
Vtb_lab8_tb_lab8::~Vtb_lab8_tb_lab8() = default;

void Vtb_lab8_tb_lab8::ctor(Vtb_lab8__Syms* symsp, const char* namep) {
    vlSymsp = symsp;
    vlNamep = strdup(Verilated::catName(vlSymsp->name(), namep));
    // Reset structure values
    Vtb_lab8_tb_lab8___ctor_var_reset(this);
}

void Vtb_lab8_tb_lab8::__Vconfigure(bool first) {
    (void)first;  // Prevent unused variable warning
}

void Vtb_lab8_tb_lab8::dtor() {
    VL_DO_DANGLING(std::free(const_cast<char*>(vlNamep)), vlNamep);
}
