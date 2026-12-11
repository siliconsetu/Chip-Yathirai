// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_lab8.h for the primary calling header

#include "Vtb_lab8__pch.h"

void Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::__VnoInFunc_load(Vtb_lab8__Syms* __restrict vlSymsp, VlUnpacked<CData/*7:0*/, 256> image) {
    VL_DEBUG_IF(VL_DBG_MSGF("+          Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::__VnoInFunc_load\n"); );
    // Body
    IData/*31:0*/ unnamedblk1__DOT__i;
    unnamedblk1__DOT__i = 0;
    unnamedblk1__DOT__i = 0U;
    while (VL_GTES_III(32, 0x000000ffU, unnamedblk1__DOT__i)) {
        this->__PVT__mem[(0x000000ffU & unnamedblk1__DOT__i)] 
            = image[(0x000000ffU & unnamedblk1__DOT__i)];
        unnamedblk1__DOT__i = ((IData)(1U) + unnamedblk1__DOT__i);
    }
    this->__PVT__pc = 0U;
    this->__PVT__a = 0U;
    this->__PVT__b = 0U;
    this->__PVT__c = 0U;
    this->__PVT__d = 0U;
    this->__PVT__carry = 0U;
    this->__PVT__halted = 0U;
    this->__PVT__illegal = 0U;
    this->__PVT__outs.clear();
    this->__PVT__trace.clear();
    this->__PVT__jnz_taken.clear();
    this->__PVT__add_a.clear();
    this->__PVT__add_b.clear();
}

void Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::__VnoInFunc_step(Vtb_lab8__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+          Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::__VnoInFunc_step\n"); );
    // Body
    CData/*7:0*/ op;
    CData/*7:0*/ x;
    op = this->__PVT__mem[this->__PVT__pc];
    x = this->__PVT__mem[(0x000000ffU & ((IData)(1U) 
                                         + (IData)(this->__PVT__pc)))];
    this->__PVT__trace.push_back(op);
    if ((0x00000080U & (IData)(op))) {
        this->__PVT__halted = 1U;
        this->__PVT__illegal = 1U;
    } else if ((0x00000040U & (IData)(op))) {
        this->__PVT__halted = 1U;
        this->__PVT__illegal = 1U;
    } else if ((0x00000020U & (IData)(op))) {
        this->__PVT__halted = 1U;
        this->__PVT__illegal = 1U;
    } else if ((0x00000010U & (IData)(op))) {
        this->__PVT__halted = 1U;
        this->__PVT__illegal = 1U;
    } else if ((8U & (IData)(op))) {
        if ((4U & (IData)(op))) {
            this->__PVT__halted = 1U;
            this->__PVT__illegal = 1U;
        } else if ((2U & (IData)(op))) {
            this->__PVT__halted = 1U;
            this->__PVT__illegal = 1U;
        } else if ((1U & (IData)(op))) {
            this->__PVT__halted = 1U;
        } else {
            this->__PVT__outs.push_back(this->__PVT__mem
                                        [x]);
            this->__PVT__pc = (0x000000ffU & ((IData)(2U) 
                                              + (IData)(this->__PVT__pc)));
        }
    } else if ((4U & (IData)(op))) {
        if ((2U & (IData)(op))) {
            if ((1U & (IData)(op))) {
                this->__PVT__jnz_taken.push_back((0U 
                                                  != (IData)(this->__PVT__d)));
                this->__PVT__pc = (0x000000ffU & ((0U 
                                                   != (IData)(this->__PVT__d))
                                                   ? (IData)(x)
                                                   : 
                                                  ((IData)(2U) 
                                                   + (IData)(this->__PVT__pc))));
            } else {
                this->__PVT__d = (0x000000ffU & ((IData)(this->__PVT__d) 
                                                 - (IData)(1U)));
                this->__PVT__pc = (0x000000ffU & ((IData)(1U) 
                                                  + (IData)(this->__PVT__pc)));
            }
        } else if ((1U & (IData)(op))) {
            this->__PVT__add_a.push_back(this->__PVT__a);
            this->__PVT__add_b.push_back(this->__PVT__b);
            this->__PVT__carry = (1U & (((IData)(this->__PVT__a) 
                                         + (IData)(this->__PVT__b)) 
                                        >> 8U));
            this->__PVT__c = (0x000000ffU & ((IData)(this->__PVT__a) 
                                             + (IData)(this->__PVT__b)));
            this->__PVT__pc = (0x000000ffU & ((IData)(1U) 
                                              + (IData)(this->__PVT__pc)));
        } else {
            this->__PVT__mem[x] = this->__PVT__c;
            this->__PVT__pc = (0x000000ffU & ((IData)(2U) 
                                              + (IData)(this->__PVT__pc)));
        }
    } else if ((2U & (IData)(op))) {
        if ((1U & (IData)(op))) {
            this->__PVT__mem[x] = this->__PVT__a;
            this->__PVT__pc = (0x000000ffU & ((IData)(2U) 
                                              + (IData)(this->__PVT__pc)));
        } else {
            this->__PVT__d = this->__PVT__mem[x];
            this->__PVT__pc = (0x000000ffU & ((IData)(2U) 
                                              + (IData)(this->__PVT__pc)));
        }
    } else if ((1U & (IData)(op))) {
        this->__PVT__b = this->__PVT__mem[x];
        this->__PVT__pc = (0x000000ffU & ((IData)(2U) 
                                          + (IData)(this->__PVT__pc)));
    } else {
        this->__PVT__a = this->__PVT__mem[x];
        this->__PVT__pc = (0x000000ffU & ((IData)(2U) 
                                          + (IData)(this->__PVT__pc)));
    }
}

void Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::__VnoInFunc_run(Vtb_lab8__Syms* __restrict vlSymsp, IData/*31:0*/ max_steps) {
    VL_DEBUG_IF(VL_DBG_MSGF("+          Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::__VnoInFunc_run\n"); );
    // Body
    IData/*31:0*/ unnamedblk1_1__DOT____Vrepeat0;
    unnamedblk1_1__DOT____Vrepeat0 = 0;
    unnamedblk1_1__DOT____Vrepeat0 = max_steps;
    {
        while (VL_LTS_III(32, 0U, unnamedblk1_1__DOT____Vrepeat0)) {
            if (this->__PVT__halted) {
                goto __Vlabel0;
            }
            this->__VnoInFunc_step(vlSymsp);
            unnamedblk1_1__DOT____Vrepeat0 = (unnamedblk1_1__DOT____Vrepeat0 
                                              - (IData)(1U));
        }
        __Vlabel0: ;
    }
}

void Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::init(Vtb_lab8__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+          Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::new\n"); );
    // Body
    _ctor_var_reset(vlSymsp);
}

void Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::_ctor_var_reset(Vtb_lab8__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+          Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::_ctor_var_reset\n"); );
    // Body
    (void)vlSymsp;  // Prevent unused variable warning
    for (int __Vi0 = 0; __Vi0 < 256; ++__Vi0) {
        __PVT__mem[__Vi0] = 0;
    }
    __PVT__pc = 0;
    __PVT__a = 0;
    __PVT__b = 0;
    __PVT__c = 0;
    __PVT__d = 0;
    __PVT__carry = 0;
    __PVT__halted = 0;
    __PVT__illegal = 0;
    __PVT__outs.atDefault() = 0;
    __PVT__trace.atDefault() = 0;
    __PVT__jnz_taken.atDefault() = 0;
    __PVT__add_a.atDefault() = 0;
    __PVT__add_b.atDefault() = 0;
}

std::string Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::to_string() const {
    VL_DEBUG_IF(VL_DBG_MSGF("+          Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::to_string\n"); );
    // Body
    return ("'{"s + to_string_middle() + "}");
}

std::string Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::to_string_middle() const {
    VL_DEBUG_IF(VL_DBG_MSGF("+          Vtb_lab8_cpu8_pkg__03a__03acpu8_iss::to_string_middle\n"); );
    // Body
    std::string out;
    out += "mem:" + VL_TO_STRING(__PVT__mem);
    out += ", pc:" + VL_TO_STRING(__PVT__pc);
    out += ", a:" + VL_TO_STRING(__PVT__a);
    out += ", b:" + VL_TO_STRING(__PVT__b);
    out += ", c:" + VL_TO_STRING(__PVT__c);
    out += ", d:" + VL_TO_STRING(__PVT__d);
    out += ", carry:" + VL_TO_STRING(__PVT__carry);
    out += ", halted:" + VL_TO_STRING(__PVT__halted);
    out += ", illegal:" + VL_TO_STRING(__PVT__illegal);
    out += ", outs:" + VL_TO_STRING(__PVT__outs);
    out += ", trace:" + VL_TO_STRING(__PVT__trace);
    out += ", jnz_taken:" + VL_TO_STRING(__PVT__jnz_taken);
    out += ", add_a:" + VL_TO_STRING(__PVT__add_a);
    out += ", add_b:" + VL_TO_STRING(__PVT__add_b);
    return (out);
}
