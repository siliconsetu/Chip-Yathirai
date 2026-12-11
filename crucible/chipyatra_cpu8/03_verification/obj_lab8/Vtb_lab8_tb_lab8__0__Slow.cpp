// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_lab8.h for the primary calling header

#include "Vtb_lab8__pch.h"

VL_ATTR_COLD void Vtb_lab8_tb_lab8___eval_static__TOP__tb_lab8(Vtb_lab8_tb_lab8* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___eval_static__TOP__tb_lab8\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.__PVT__clk = 0U;
    vlSelfRef.__PVT__rst_n = 0U;
    vlSelfRef.__PVT__errors = 0U;
}

VL_ATTR_COLD void Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8(Vtb_lab8_tb_lab8* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    IData/*31:0*/ __PVT__dut__DOT__u_ram__DOT__i;
    __PVT__dut__DOT__u_ram__DOT__i = 0;
    // Body
    __PVT__dut__DOT__u_ram__DOT__i = 0U;
    while (VL_GTS_III(32, 0x00000100U, __PVT__dut__DOT__u_ram__DOT__i)) {
        vlSelfRef.__PVT__dut__DOT__u_ram__DOT__mem[(0x000000ffU 
                                                    & __PVT__dut__DOT__u_ram__DOT__i)] = 0U;
        __PVT__dut__DOT__u_ram__DOT__i = ((IData)(1U) 
                                          + __PVT__dut__DOT__u_ram__DOT__i);
    }
}

VL_ATTR_COLD void Vtb_lab8_tb_lab8___stl_sequent__TOP__tb_lab8__0(Vtb_lab8_tb_lab8* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___stl_sequent__TOP__tb_lab8__0\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.__PVT__dut__DOT__we = 0U;
    vlSelfRef.__PVT__dut__DOT__wdata = 0U;
    if ((4U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))) {
        if ((2U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))) {
            if ((1U & (~ (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state)))) {
                vlSelfRef.__PVT__dut__DOT__we = 1U;
                vlSelfRef.__PVT__dut__DOT__wdata = 
                    ((3U == (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))
                      ? (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__a)
                      : (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__c));
            }
            vlSelfRef.__PVT__dut__DOT__addr = (0x000000ffU 
                                               & ((1U 
                                                   & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))
                                                   ? (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)
                                                   : (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ar)));
        } else {
            vlSelfRef.__PVT__dut__DOT__addr = (0x000000ffU 
                                               & ((1U 
                                                   & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))
                                                   ? (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)
                                                   : (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ar)));
        }
    } else {
        vlSelfRef.__PVT__dut__DOT__addr = (0x000000ffU 
                                           & ((2U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))
                                               ? ((1U 
                                                   & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))
                                                   ? (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)
                                                   : 
                                                  ((IData)(1U) 
                                                   + (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)))
                                               : (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)));
    }
}

VL_ATTR_COLD void Vtb_lab8_tb_lab8___ctor_var_reset(Vtb_lab8_tb_lab8* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___ctor_var_reset\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    const uint64_t __VscopeHash = VL_MURMUR64_HASH(vlSelf->vlNamep);
    vlSelf->__PVT__out_data = VL_SCOPED_RAND_RESET_I(8, __VscopeHash, 10144880484820144978ull);
    vlSelf->__PVT__out_valid = VL_SCOPED_RAND_RESET_I(1, __VscopeHash, 2886291494070200219ull);
    vlSelf->__PVT__halted = VL_SCOPED_RAND_RESET_I(1, __VscopeHash, 18300898478658917723ull);
    vlSelf->__PVT__illegal = VL_SCOPED_RAND_RESET_I(1, __VscopeHash, 14027783744025561445ull);
    vlSelf->__PVT__carry = VL_SCOPED_RAND_RESET_I(1, __VscopeHash, 16970673489425401941ull);
    vlSelf->__PVT__got.atDefault() = 0;
    vlSelf->__PVT__dut__DOT__addr = VL_SCOPED_RAND_RESET_I(8, __VscopeHash, 11810959497706273148ull);
    vlSelf->__PVT__dut__DOT__wdata = VL_SCOPED_RAND_RESET_I(8, __VscopeHash, 8599954908640678815ull);
    vlSelf->__PVT__dut__DOT__rdata = VL_SCOPED_RAND_RESET_I(8, __VscopeHash, 2147440906901318303ull);
    vlSelf->__PVT__dut__DOT__we = VL_SCOPED_RAND_RESET_I(1, __VscopeHash, 1884719765816834221ull);
    vlSelf->__PVT__dut__DOT__u_core__DOT__state = VL_SCOPED_RAND_RESET_I(3, __VscopeHash, 8723255486095450498ull);
    vlSelf->__PVT__dut__DOT__u_core__DOT__pc = VL_SCOPED_RAND_RESET_I(8, __VscopeHash, 16178218621745477045ull);
    vlSelf->__PVT__dut__DOT__u_core__DOT__ar = VL_SCOPED_RAND_RESET_I(8, __VscopeHash, 9969178478664137124ull);
    vlSelf->__PVT__dut__DOT__u_core__DOT__ir = VL_SCOPED_RAND_RESET_I(8, __VscopeHash, 1902607403850323798ull);
    vlSelf->__PVT__dut__DOT__u_core__DOT__a = VL_SCOPED_RAND_RESET_I(8, __VscopeHash, 12855740068781235339ull);
    vlSelf->__PVT__dut__DOT__u_core__DOT__b = VL_SCOPED_RAND_RESET_I(8, __VscopeHash, 8809874905323206855ull);
    vlSelf->__PVT__dut__DOT__u_core__DOT__c = VL_SCOPED_RAND_RESET_I(8, __VscopeHash, 8771301454998350841ull);
    vlSelf->__PVT__dut__DOT__u_core__DOT__d = VL_SCOPED_RAND_RESET_I(8, __VscopeHash, 11073512841791256413ull);
    for (int __Vi0 = 0; __Vi0 < 256; ++__Vi0) {
        vlSelf->__PVT__dut__DOT__u_ram__DOT__mem[__Vi0] = VL_SCOPED_RAND_RESET_I(8, __VscopeHash, 7289171112540449554ull);
    }
    vlSelf->__VdlyVal__dut__DOT__u_ram__DOT__mem__v0 = 0;
    vlSelf->__VdlyDim0__dut__DOT__u_ram__DOT__mem__v0 = 0;
    vlSelf->__VdlySet__dut__DOT__u_ram__DOT__mem__v0 = 0;
}
