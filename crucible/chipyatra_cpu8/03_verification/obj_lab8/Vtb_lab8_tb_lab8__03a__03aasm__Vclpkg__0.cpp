// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_lab8.h for the primary calling header

#include "Vtb_lab8__pch.h"

void Vtb_lab8_tb_lab8__03a__03aasm::init(Vtb_lab8__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+        Vtb_lab8_tb_lab8__03a__03aasm::new\n"); );
    // Body
    _ctor_var_reset(vlSymsp);
    IData/*31:0*/ unnamedblk1__DOT__i;
    unnamedblk1__DOT__i = 0;
    unnamedblk1__DOT__i = 0U;
    while (VL_GTES_III(32, 0x000000ffU, unnamedblk1__DOT__i)) {
        this->__PVT__image[(0x000000ffU & unnamedblk1__DOT__i)] = 0U;
        unnamedblk1__DOT__i = ((IData)(1U) + unnamedblk1__DOT__i);
    }
    this->__PVT__pc = 0U;
}

void Vtb_lab8_tb_lab8__03a__03aasm::__VnoInFunc_op1(Vtb_lab8__Syms* __restrict vlSymsp, CData/*7:0*/ o) {
    VL_DEBUG_IF(VL_DBG_MSGF("+        Vtb_lab8_tb_lab8__03a__03aasm::__VnoInFunc_op1\n"); );
    // Body
    IData/*31:0*/ __Vincrement1;
    __Vincrement1 = 0;
    __Vincrement1 = this->__PVT__pc;
    this->__PVT__pc = ((IData)(1U) + this->__PVT__pc);
    this->__PVT__image[(0x000000ffU & __Vincrement1)] 
        = o;
}

void Vtb_lab8_tb_lab8__03a__03aasm::__VnoInFunc_op2(Vtb_lab8__Syms* __restrict vlSymsp, CData/*7:0*/ o, CData/*7:0*/ x) {
    VL_DEBUG_IF(VL_DBG_MSGF("+        Vtb_lab8_tb_lab8__03a__03aasm::__VnoInFunc_op2\n"); );
    // Body
    IData/*31:0*/ __Vincrement3;
    __Vincrement3 = 0;
    IData/*31:0*/ __Vincrement2;
    __Vincrement2 = 0;
    __Vincrement2 = this->__PVT__pc;
    this->__PVT__pc = ((IData)(1U) + this->__PVT__pc);
    this->__PVT__image[(0x000000ffU & __Vincrement2)] 
        = o;
    __Vincrement3 = this->__PVT__pc;
    this->__PVT__pc = ((IData)(1U) + this->__PVT__pc);
    this->__PVT__image[(0x000000ffU & __Vincrement3)] 
        = x;
}

void Vtb_lab8_tb_lab8__03a__03aasm::__VnoInFunc_data(Vtb_lab8__Syms* __restrict vlSymsp, CData/*7:0*/ adr, CData/*7:0*/ v) {
    VL_DEBUG_IF(VL_DBG_MSGF("+        Vtb_lab8_tb_lab8__03a__03aasm::__VnoInFunc_data\n"); );
    // Body
    this->__PVT__image[adr] = v;
}

void Vtb_lab8_tb_lab8__03a__03aasm::_ctor_var_reset(Vtb_lab8__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+        Vtb_lab8_tb_lab8__03a__03aasm::_ctor_var_reset\n"); );
    // Body
    (void)vlSymsp;  // Prevent unused variable warning
    for (int __Vi0 = 0; __Vi0 < 256; ++__Vi0) {
        __PVT__image[__Vi0] = 0;
    }
    __PVT__pc = 0;
}

std::string Vtb_lab8_tb_lab8__03a__03aasm::to_string() const {
    VL_DEBUG_IF(VL_DBG_MSGF("+        Vtb_lab8_tb_lab8__03a__03aasm::to_string\n"); );
    // Body
    return ("'{"s + to_string_middle() + "}");
}

std::string Vtb_lab8_tb_lab8__03a__03aasm::to_string_middle() const {
    VL_DEBUG_IF(VL_DBG_MSGF("+        Vtb_lab8_tb_lab8__03a__03aasm::to_string_middle\n"); );
    // Body
    std::string out;
    out += "image:" + VL_TO_STRING(__PVT__image);
    out += ", pc:" + VL_TO_STRING(__PVT__pc);
    return (out);
}
