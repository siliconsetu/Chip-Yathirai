// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_lab8.h for the primary calling header

#include "Vtb_lab8__pch.h"

void Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0(Vtb_lab8___024root* vlSelf, const char* __VeventDescription);
void Vtb_lab8___024root____VbeforeTrig_hbfe7545e__0(Vtb_lab8___024root* vlSelf, const char* __VeventDescription);
VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_1__0(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_1__sync);
VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_1__1(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_1__sync);
VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_2__0(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_2__sync);
VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_2__1(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_2__sync);
VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_3__0(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_3__sync);
VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_3__1(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_3__sync);
VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_4__0(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_4__sync);
VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_4__1(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_4__sync);

VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    VlClassRef<Vtb_lab8_tb_lab8__03a__03aasm> __Vtask_check__6__p;
    IData/*31:0*/ __Vtask_check__6__unnamedblk1_1__DOT____Vrepeat0;
    __Vtask_check__6__unnamedblk1_1__DOT____Vrepeat0 = 0;
    IData/*31:0*/ __Vtask_check__6__unnamedblk1__DOT__i;
    __Vtask_check__6__unnamedblk1__DOT__i = 0;
    VlClassRef<Vtb_lab8_cpu8_pkg__03a__03acpu8_iss> __Vtask_check__6__m;
    VlClassRef<Vtb_lab8_tb_lab8__03a__03aasm> __Vtask_check__20__p;
    IData/*31:0*/ __Vtask_check__20__unnamedblk1_1__DOT____Vrepeat0;
    __Vtask_check__20__unnamedblk1_1__DOT____Vrepeat0 = 0;
    IData/*31:0*/ __Vtask_check__20__unnamedblk1__DOT__i;
    __Vtask_check__20__unnamedblk1__DOT__i = 0;
    VlClassRef<Vtb_lab8_cpu8_pkg__03a__03acpu8_iss> __Vtask_check__20__m;
    VlClassRef<Vtb_lab8_tb_lab8__03a__03aasm> __Vtask_check__39__p;
    IData/*31:0*/ __Vtask_check__39__unnamedblk1_1__DOT____Vrepeat0;
    __Vtask_check__39__unnamedblk1_1__DOT____Vrepeat0 = 0;
    IData/*31:0*/ __Vtask_check__39__unnamedblk1__DOT__i;
    __Vtask_check__39__unnamedblk1__DOT__i = 0;
    VlClassRef<Vtb_lab8_cpu8_pkg__03a__03acpu8_iss> __Vtask_check__39__m;
    VlClassRef<Vtb_lab8_tb_lab8__03a__03aasm> __Vtask_check__45__p;
    IData/*31:0*/ __Vtask_check__45__unnamedblk1_1__DOT____Vrepeat0;
    __Vtask_check__45__unnamedblk1_1__DOT____Vrepeat0 = 0;
    IData/*31:0*/ __Vtask_check__45__unnamedblk1__DOT__i;
    __Vtask_check__45__unnamedblk1__DOT__i = 0;
    VlClassRef<Vtb_lab8_cpu8_pkg__03a__03acpu8_iss> __Vtask_check__45__m;
    std::string __Vtemp_1;
    std::string __Vtemp_2;
    std::string __Vtemp_3;
    std::string __Vtemp_4;
    std::string __Vtemp_5;
    std::string __Vtemp_6;
    std::string __Vtemp_7;
    std::string __Vtemp_8;
    std::string __Vtemp_9;
    std::string __Vtemp_10;
    std::string __Vtemp_11;
    std::string __Vtemp_12;
    // Body
    vlSelfRef.__PVT__unnamedblk2__DOT__p = VL_NEW(Vtb_lab8_tb_lab8__03a__03aasm, vlSymsp);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 42)->__VnoInFunc_data(vlSymsp, 0xc8U, 0x5aU);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 42)->__VnoInFunc_op2(vlSymsp, 0U, 0xc8U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 42)->__VnoInFunc_op2(vlSymsp, 3U, 0xc9U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 42)->__VnoInFunc_op2(vlSymsp, 8U, 0xc9U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 42)->__VnoInFunc_op1(vlSymsp, 9U);
    __Vtask_check__6__p = vlSelfRef.__PVT__unnamedblk2__DOT__p;
    vlSelfRef.__Vtask_check__6__name = "load_out"s;
    __Vtask_check__6__unnamedblk1_1__DOT____Vrepeat0 = 0;
    __Vtask_check__6__unnamedblk1__DOT__i = 0U;
    __Vtask_check__6__m = VL_NEW(Vtb_lab8_cpu8_pkg__03a__03acpu8_iss, vlSymsp);
    vlSelfRef.__PVT__rst_n = 0U;
    vlSelfRef.__PVT__got.clear();
    __Vtask_check__6__unnamedblk1_1__DOT____Vrepeat0 = 2U;
    while (VL_LTS_III(32, 0U, __Vtask_check__6__unnamedblk1_1__DOT____Vrepeat0)) {
        Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0((&vlSymsp->TOP), 
                                                       "@(posedge tb_lab8.clk)");
        co_await vlSymsp->TOP.__VtrigSched_hbfe7578c__0.trigger(0U, 
                                                                vlProcess, 
                                                                "@(posedge tb_lab8.clk)", 
                                                                "mentor/lab8/tb_lab8.sv", 
                                                                27);
        __Vtask_check__6__unnamedblk1_1__DOT____Vrepeat0 
            = (__Vtask_check__6__unnamedblk1_1__DOT____Vrepeat0 
               - (IData)(1U));
    }
    __Vtask_check__6__unnamedblk1__DOT__i = 0U;
    while (VL_GTES_III(32, 0x000000ffU, __Vtask_check__6__unnamedblk1__DOT__i)) {
        vlSelfRef.__PVT__dut__DOT__u_ram__DOT__mem[(0x000000ffU 
                                                    & __Vtask_check__6__unnamedblk1__DOT__i)] 
            = VL_NULL_CHECK(__Vtask_check__6__p, "mentor/lab8/tb_lab8.sv", 28)
            ->__PVT__image[(0x000000ffU & __Vtask_check__6__unnamedblk1__DOT__i)];
        __Vtask_check__6__unnamedblk1__DOT__i = ((IData)(1U) 
                                                 + __Vtask_check__6__unnamedblk1__DOT__i);
    }
    VL_NULL_CHECK(__Vtask_check__6__m, "mentor/lab8/tb_lab8.sv", 29)->__VnoInFunc_load(vlSymsp, VL_NULL_CHECK(__Vtask_check__6__p, "mentor/lab8/tb_lab8.sv", 29)
                                                                                ->__PVT__image);
    VL_NULL_CHECK(__Vtask_check__6__m, "mentor/lab8/tb_lab8.sv", 29)->__VnoInFunc_run(vlSymsp, 0x000186a0U);
    Vtb_lab8___024root____VbeforeTrig_hbfe7545e__0((&vlSymsp->TOP), 
                                                   "@(negedge tb_lab8.clk)");
    co_await vlSymsp->TOP.__VtrigSched_hbfe7545e__0.trigger(0U, 
                                                            vlProcess, 
                                                            "@(negedge tb_lab8.clk)", 
                                                            "mentor/lab8/tb_lab8.sv", 
                                                            30);
    vlSelfRef.__PVT__rst_n = 1U;
    VlForkSync __Vfork_1__sync;
    __Vfork_1__sync.init(1U, vlProcess);
    Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_1__0(vlSelf, std::make_shared<VlProcess>(vlProcess), __Vfork_1__sync);
    Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_1__1(vlSelf, std::make_shared<VlProcess>(vlProcess), __Vfork_1__sync);
    co_await __Vfork_1__sync.join(vlProcess, "mentor/lab8/tb_lab8.sv", 
                                  31);
    vlProcess->disableFork();
    Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0((&vlSymsp->TOP), 
                                                   "@(posedge tb_lab8.clk)");
    co_await vlSymsp->TOP.__VtrigSched_hbfe7578c__0.trigger(0U, 
                                                            vlProcess, 
                                                            "@(posedge tb_lab8.clk)", 
                                                            "mentor/lab8/tb_lab8.sv", 
                                                            33);
    if ((((vlSelfRef.__PVT__got != VL_NULL_CHECK(__Vtask_check__6__m, "mentor/lab8/tb_lab8.sv", 34)
           ->__PVT__outs) || ((IData)(vlSelfRef.__PVT__carry) 
                              != VL_NULL_CHECK(__Vtask_check__6__m, "mentor/lab8/tb_lab8.sv", 34)
                              ->__PVT__carry)) || ((IData)(vlSelfRef.__PVT__illegal) 
                                                   != VL_NULL_CHECK(__Vtask_check__6__m, "mentor/lab8/tb_lab8.sv", 34)
                                                   ->__PVT__illegal))) {
        vlSelfRef.__PVT__errors = ((IData)(1U) + vlSelfRef.__PVT__errors);
        __Vtemp_1 = VL_TO_STRING_DEREF(vlSelfRef.__PVT__got);
        __Vtemp_2 = VL_TO_STRING_DEREF(VL_NULL_CHECK(__Vtask_check__6__m, "mentor/lab8/tb_lab8.sv", 35)
                                       ->__PVT__outs);
        VL_WRITEF_NX("FAIL %-12s dut=%p model=%p carry %b/%b\n",5
                     , 'S',&(vlSelfRef.__Vtask_check__6__name)
                     , '!',&(__Vtemp_1), '!',&(__Vtemp_2)
                     , '#',1,(IData)(vlSelfRef.__PVT__carry)
                     , '#',1,VL_NULL_CHECK(__Vtask_check__6__m, "mentor/lab8/tb_lab8.sv", 35)
                     ->__PVT__carry);
    } else {
        __Vtemp_3 = VL_TO_STRING_DEREF(vlSelfRef.__PVT__got);
        VL_WRITEF_NX("PASS %-12s outs=%p\n",2, 'S',&(vlSelfRef.__Vtask_check__6__name)
                     , '!',&(__Vtemp_3));
    }
    vlSelfRef.__PVT__unnamedblk2__DOT__p = VL_NEW(Vtb_lab8_tb_lab8__03a__03aasm, vlSymsp);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 44)->__VnoInFunc_data(vlSymsp, 0xc8U, 0xc8U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 44)->__VnoInFunc_data(vlSymsp, 0xc9U, 0x64U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 44)->__VnoInFunc_op2(vlSymsp, 0U, 0xc8U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 44)->__VnoInFunc_op2(vlSymsp, 1U, 0xc9U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 44)->__VnoInFunc_op1(vlSymsp, 5U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 44)->__VnoInFunc_op2(vlSymsp, 4U, 0xcaU);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 44)->__VnoInFunc_op2(vlSymsp, 8U, 0xcaU);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 44)->__VnoInFunc_op1(vlSymsp, 9U);
    __Vtask_check__20__p = vlSelfRef.__PVT__unnamedblk2__DOT__p;
    vlSelfRef.__Vtask_check__20__name = "add_carry"s;
    __Vtask_check__20__unnamedblk1_1__DOT____Vrepeat0 = 0;
    __Vtask_check__20__unnamedblk1__DOT__i = 0U;
    __Vtask_check__20__m = VL_NEW(Vtb_lab8_cpu8_pkg__03a__03acpu8_iss, vlSymsp);
    vlSelfRef.__PVT__rst_n = 0U;
    vlSelfRef.__PVT__got.clear();
    __Vtask_check__20__unnamedblk1_1__DOT____Vrepeat0 = 2U;
    while (VL_LTS_III(32, 0U, __Vtask_check__20__unnamedblk1_1__DOT____Vrepeat0)) {
        Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0((&vlSymsp->TOP), 
                                                       "@(posedge tb_lab8.clk)");
        co_await vlSymsp->TOP.__VtrigSched_hbfe7578c__0.trigger(0U, 
                                                                vlProcess, 
                                                                "@(posedge tb_lab8.clk)", 
                                                                "mentor/lab8/tb_lab8.sv", 
                                                                27);
        __Vtask_check__20__unnamedblk1_1__DOT____Vrepeat0 
            = (__Vtask_check__20__unnamedblk1_1__DOT____Vrepeat0 
               - (IData)(1U));
    }
    __Vtask_check__20__unnamedblk1__DOT__i = 0U;
    while (VL_GTES_III(32, 0x000000ffU, __Vtask_check__20__unnamedblk1__DOT__i)) {
        vlSelfRef.__PVT__dut__DOT__u_ram__DOT__mem[(0x000000ffU 
                                                    & __Vtask_check__20__unnamedblk1__DOT__i)] 
            = VL_NULL_CHECK(__Vtask_check__20__p, "mentor/lab8/tb_lab8.sv", 28)
            ->__PVT__image[(0x000000ffU & __Vtask_check__20__unnamedblk1__DOT__i)];
        __Vtask_check__20__unnamedblk1__DOT__i = ((IData)(1U) 
                                                  + __Vtask_check__20__unnamedblk1__DOT__i);
    }
    VL_NULL_CHECK(__Vtask_check__20__m, "mentor/lab8/tb_lab8.sv", 29)->__VnoInFunc_load(vlSymsp, VL_NULL_CHECK(__Vtask_check__20__p, "mentor/lab8/tb_lab8.sv", 29)
                                                                                ->__PVT__image);
    VL_NULL_CHECK(__Vtask_check__20__m, "mentor/lab8/tb_lab8.sv", 29)->__VnoInFunc_run(vlSymsp, 0x000186a0U);
    Vtb_lab8___024root____VbeforeTrig_hbfe7545e__0((&vlSymsp->TOP), 
                                                   "@(negedge tb_lab8.clk)");
    co_await vlSymsp->TOP.__VtrigSched_hbfe7545e__0.trigger(0U, 
                                                            vlProcess, 
                                                            "@(negedge tb_lab8.clk)", 
                                                            "mentor/lab8/tb_lab8.sv", 
                                                            30);
    vlSelfRef.__PVT__rst_n = 1U;
    VlForkSync __Vfork_2__sync;
    __Vfork_2__sync.init(1U, vlProcess);
    Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_2__0(vlSelf, std::make_shared<VlProcess>(vlProcess), __Vfork_2__sync);
    Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_2__1(vlSelf, std::make_shared<VlProcess>(vlProcess), __Vfork_2__sync);
    co_await __Vfork_2__sync.join(vlProcess, "mentor/lab8/tb_lab8.sv", 
                                  31);
    vlProcess->disableFork();
    Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0((&vlSymsp->TOP), 
                                                   "@(posedge tb_lab8.clk)");
    co_await vlSymsp->TOP.__VtrigSched_hbfe7578c__0.trigger(0U, 
                                                            vlProcess, 
                                                            "@(posedge tb_lab8.clk)", 
                                                            "mentor/lab8/tb_lab8.sv", 
                                                            33);
    if ((((vlSelfRef.__PVT__got != VL_NULL_CHECK(__Vtask_check__20__m, "mentor/lab8/tb_lab8.sv", 34)
           ->__PVT__outs) || ((IData)(vlSelfRef.__PVT__carry) 
                              != VL_NULL_CHECK(__Vtask_check__20__m, "mentor/lab8/tb_lab8.sv", 34)
                              ->__PVT__carry)) || ((IData)(vlSelfRef.__PVT__illegal) 
                                                   != VL_NULL_CHECK(__Vtask_check__20__m, "mentor/lab8/tb_lab8.sv", 34)
                                                   ->__PVT__illegal))) {
        vlSelfRef.__PVT__errors = ((IData)(1U) + vlSelfRef.__PVT__errors);
        __Vtemp_4 = VL_TO_STRING_DEREF(vlSelfRef.__PVT__got);
        __Vtemp_5 = VL_TO_STRING_DEREF(VL_NULL_CHECK(__Vtask_check__20__m, "mentor/lab8/tb_lab8.sv", 35)
                                       ->__PVT__outs);
        VL_WRITEF_NX("FAIL %-12s dut=%p model=%p carry %b/%b\n",5
                     , 'S',&(vlSelfRef.__Vtask_check__20__name)
                     , '!',&(__Vtemp_4), '!',&(__Vtemp_5)
                     , '#',1,(IData)(vlSelfRef.__PVT__carry)
                     , '#',1,VL_NULL_CHECK(__Vtask_check__20__m, "mentor/lab8/tb_lab8.sv", 35)
                     ->__PVT__carry);
    } else {
        __Vtemp_6 = VL_TO_STRING_DEREF(vlSelfRef.__PVT__got);
        VL_WRITEF_NX("PASS %-12s outs=%p\n",2, 'S',&(vlSelfRef.__Vtask_check__20__name)
                     , '!',&(__Vtemp_6));
    }
    vlSelfRef.__PVT__unnamedblk2__DOT__p = VL_NEW(Vtb_lab8_tb_lab8__03a__03aasm, vlSymsp);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 46)->__VnoInFunc_data(vlSymsp, 0xc8U, 3U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 46)->__VnoInFunc_data(vlSymsp, 0xc9U, 1U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 46)->__VnoInFunc_data(vlSymsp, 0xcaU, 0U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 47)->__VnoInFunc_op2(vlSymsp, 2U, 0xc8U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 47)->__VnoInFunc_op2(vlSymsp, 0U, 0xcaU);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 47)->__VnoInFunc_op2(vlSymsp, 1U, 0xc9U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 48)->__VnoInFunc_op1(vlSymsp, 5U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 48)->__VnoInFunc_op2(vlSymsp, 4U, 0xcaU);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 48)->__VnoInFunc_op2(vlSymsp, 8U, 0xcaU);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 49)->__VnoInFunc_op2(vlSymsp, 0U, 0xcaU);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 49)->__VnoInFunc_op1(vlSymsp, 6U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 49)->__VnoInFunc_op2(vlSymsp, 7U, 6U);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 49)->__VnoInFunc_op1(vlSymsp, 9U);
    __Vtask_check__39__p = vlSelfRef.__PVT__unnamedblk2__DOT__p;
    vlSelfRef.__Vtask_check__39__name = "loop"s;
    __Vtask_check__39__unnamedblk1_1__DOT____Vrepeat0 = 0;
    __Vtask_check__39__unnamedblk1__DOT__i = 0U;
    __Vtask_check__39__m = VL_NEW(Vtb_lab8_cpu8_pkg__03a__03acpu8_iss, vlSymsp);
    vlSelfRef.__PVT__rst_n = 0U;
    vlSelfRef.__PVT__got.clear();
    __Vtask_check__39__unnamedblk1_1__DOT____Vrepeat0 = 2U;
    while (VL_LTS_III(32, 0U, __Vtask_check__39__unnamedblk1_1__DOT____Vrepeat0)) {
        Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0((&vlSymsp->TOP), 
                                                       "@(posedge tb_lab8.clk)");
        co_await vlSymsp->TOP.__VtrigSched_hbfe7578c__0.trigger(0U, 
                                                                vlProcess, 
                                                                "@(posedge tb_lab8.clk)", 
                                                                "mentor/lab8/tb_lab8.sv", 
                                                                27);
        __Vtask_check__39__unnamedblk1_1__DOT____Vrepeat0 
            = (__Vtask_check__39__unnamedblk1_1__DOT____Vrepeat0 
               - (IData)(1U));
    }
    __Vtask_check__39__unnamedblk1__DOT__i = 0U;
    while (VL_GTES_III(32, 0x000000ffU, __Vtask_check__39__unnamedblk1__DOT__i)) {
        vlSelfRef.__PVT__dut__DOT__u_ram__DOT__mem[(0x000000ffU 
                                                    & __Vtask_check__39__unnamedblk1__DOT__i)] 
            = VL_NULL_CHECK(__Vtask_check__39__p, "mentor/lab8/tb_lab8.sv", 28)
            ->__PVT__image[(0x000000ffU & __Vtask_check__39__unnamedblk1__DOT__i)];
        __Vtask_check__39__unnamedblk1__DOT__i = ((IData)(1U) 
                                                  + __Vtask_check__39__unnamedblk1__DOT__i);
    }
    VL_NULL_CHECK(__Vtask_check__39__m, "mentor/lab8/tb_lab8.sv", 29)->__VnoInFunc_load(vlSymsp, VL_NULL_CHECK(__Vtask_check__39__p, "mentor/lab8/tb_lab8.sv", 29)
                                                                                ->__PVT__image);
    VL_NULL_CHECK(__Vtask_check__39__m, "mentor/lab8/tb_lab8.sv", 29)->__VnoInFunc_run(vlSymsp, 0x000186a0U);
    Vtb_lab8___024root____VbeforeTrig_hbfe7545e__0((&vlSymsp->TOP), 
                                                   "@(negedge tb_lab8.clk)");
    co_await vlSymsp->TOP.__VtrigSched_hbfe7545e__0.trigger(0U, 
                                                            vlProcess, 
                                                            "@(negedge tb_lab8.clk)", 
                                                            "mentor/lab8/tb_lab8.sv", 
                                                            30);
    vlSelfRef.__PVT__rst_n = 1U;
    VlForkSync __Vfork_3__sync;
    __Vfork_3__sync.init(1U, vlProcess);
    Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_3__0(vlSelf, std::make_shared<VlProcess>(vlProcess), __Vfork_3__sync);
    Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_3__1(vlSelf, std::make_shared<VlProcess>(vlProcess), __Vfork_3__sync);
    co_await __Vfork_3__sync.join(vlProcess, "mentor/lab8/tb_lab8.sv", 
                                  31);
    vlProcess->disableFork();
    Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0((&vlSymsp->TOP), 
                                                   "@(posedge tb_lab8.clk)");
    co_await vlSymsp->TOP.__VtrigSched_hbfe7578c__0.trigger(0U, 
                                                            vlProcess, 
                                                            "@(posedge tb_lab8.clk)", 
                                                            "mentor/lab8/tb_lab8.sv", 
                                                            33);
    if ((((vlSelfRef.__PVT__got != VL_NULL_CHECK(__Vtask_check__39__m, "mentor/lab8/tb_lab8.sv", 34)
           ->__PVT__outs) || ((IData)(vlSelfRef.__PVT__carry) 
                              != VL_NULL_CHECK(__Vtask_check__39__m, "mentor/lab8/tb_lab8.sv", 34)
                              ->__PVT__carry)) || ((IData)(vlSelfRef.__PVT__illegal) 
                                                   != VL_NULL_CHECK(__Vtask_check__39__m, "mentor/lab8/tb_lab8.sv", 34)
                                                   ->__PVT__illegal))) {
        vlSelfRef.__PVT__errors = ((IData)(1U) + vlSelfRef.__PVT__errors);
        __Vtemp_7 = VL_TO_STRING_DEREF(vlSelfRef.__PVT__got);
        __Vtemp_8 = VL_TO_STRING_DEREF(VL_NULL_CHECK(__Vtask_check__39__m, "mentor/lab8/tb_lab8.sv", 35)
                                       ->__PVT__outs);
        VL_WRITEF_NX("FAIL %-12s dut=%p model=%p carry %b/%b\n",5
                     , 'S',&(vlSelfRef.__Vtask_check__39__name)
                     , '!',&(__Vtemp_7), '!',&(__Vtemp_8)
                     , '#',1,(IData)(vlSelfRef.__PVT__carry)
                     , '#',1,VL_NULL_CHECK(__Vtask_check__39__m, "mentor/lab8/tb_lab8.sv", 35)
                     ->__PVT__carry);
    } else {
        __Vtemp_9 = VL_TO_STRING_DEREF(vlSelfRef.__PVT__got);
        VL_WRITEF_NX("PASS %-12s outs=%p\n",2, 'S',&(vlSelfRef.__Vtask_check__39__name)
                     , '!',&(__Vtemp_9));
    }
    vlSelfRef.__PVT__unnamedblk2__DOT__p = VL_NEW(Vtb_lab8_tb_lab8__03a__03aasm, vlSymsp);
    VL_NULL_CHECK(vlSelfRef.__PVT__unnamedblk2__DOT__p, "mentor/lab8/tb_lab8.sv", 51)->__PVT__image[0U] = 0xeeU;
    __Vtask_check__45__p = vlSelfRef.__PVT__unnamedblk2__DOT__p;
    vlSelfRef.__Vtask_check__45__name = "illegal"s;
    __Vtask_check__45__unnamedblk1_1__DOT____Vrepeat0 = 0;
    __Vtask_check__45__unnamedblk1__DOT__i = 0U;
    __Vtask_check__45__m = VL_NEW(Vtb_lab8_cpu8_pkg__03a__03acpu8_iss, vlSymsp);
    vlSelfRef.__PVT__rst_n = 0U;
    vlSelfRef.__PVT__got.clear();
    __Vtask_check__45__unnamedblk1_1__DOT____Vrepeat0 = 2U;
    while (VL_LTS_III(32, 0U, __Vtask_check__45__unnamedblk1_1__DOT____Vrepeat0)) {
        Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0((&vlSymsp->TOP), 
                                                       "@(posedge tb_lab8.clk)");
        co_await vlSymsp->TOP.__VtrigSched_hbfe7578c__0.trigger(0U, 
                                                                vlProcess, 
                                                                "@(posedge tb_lab8.clk)", 
                                                                "mentor/lab8/tb_lab8.sv", 
                                                                27);
        __Vtask_check__45__unnamedblk1_1__DOT____Vrepeat0 
            = (__Vtask_check__45__unnamedblk1_1__DOT____Vrepeat0 
               - (IData)(1U));
    }
    __Vtask_check__45__unnamedblk1__DOT__i = 0U;
    while (VL_GTES_III(32, 0x000000ffU, __Vtask_check__45__unnamedblk1__DOT__i)) {
        vlSelfRef.__PVT__dut__DOT__u_ram__DOT__mem[(0x000000ffU 
                                                    & __Vtask_check__45__unnamedblk1__DOT__i)] 
            = VL_NULL_CHECK(__Vtask_check__45__p, "mentor/lab8/tb_lab8.sv", 28)
            ->__PVT__image[(0x000000ffU & __Vtask_check__45__unnamedblk1__DOT__i)];
        __Vtask_check__45__unnamedblk1__DOT__i = ((IData)(1U) 
                                                  + __Vtask_check__45__unnamedblk1__DOT__i);
    }
    VL_NULL_CHECK(__Vtask_check__45__m, "mentor/lab8/tb_lab8.sv", 29)->__VnoInFunc_load(vlSymsp, VL_NULL_CHECK(__Vtask_check__45__p, "mentor/lab8/tb_lab8.sv", 29)
                                                                                ->__PVT__image);
    VL_NULL_CHECK(__Vtask_check__45__m, "mentor/lab8/tb_lab8.sv", 29)->__VnoInFunc_run(vlSymsp, 0x000186a0U);
    Vtb_lab8___024root____VbeforeTrig_hbfe7545e__0((&vlSymsp->TOP), 
                                                   "@(negedge tb_lab8.clk)");
    co_await vlSymsp->TOP.__VtrigSched_hbfe7545e__0.trigger(0U, 
                                                            vlProcess, 
                                                            "@(negedge tb_lab8.clk)", 
                                                            "mentor/lab8/tb_lab8.sv", 
                                                            30);
    vlSelfRef.__PVT__rst_n = 1U;
    VlForkSync __Vfork_4__sync;
    __Vfork_4__sync.init(1U, vlProcess);
    Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_4__0(vlSelf, std::make_shared<VlProcess>(vlProcess), __Vfork_4__sync);
    Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_4__1(vlSelf, std::make_shared<VlProcess>(vlProcess), __Vfork_4__sync);
    co_await __Vfork_4__sync.join(vlProcess, "mentor/lab8/tb_lab8.sv", 
                                  31);
    vlProcess->disableFork();
    Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0((&vlSymsp->TOP), 
                                                   "@(posedge tb_lab8.clk)");
    co_await vlSymsp->TOP.__VtrigSched_hbfe7578c__0.trigger(0U, 
                                                            vlProcess, 
                                                            "@(posedge tb_lab8.clk)", 
                                                            "mentor/lab8/tb_lab8.sv", 
                                                            33);
    if ((((vlSelfRef.__PVT__got != VL_NULL_CHECK(__Vtask_check__45__m, "mentor/lab8/tb_lab8.sv", 34)
           ->__PVT__outs) || ((IData)(vlSelfRef.__PVT__carry) 
                              != VL_NULL_CHECK(__Vtask_check__45__m, "mentor/lab8/tb_lab8.sv", 34)
                              ->__PVT__carry)) || ((IData)(vlSelfRef.__PVT__illegal) 
                                                   != VL_NULL_CHECK(__Vtask_check__45__m, "mentor/lab8/tb_lab8.sv", 34)
                                                   ->__PVT__illegal))) {
        vlSelfRef.__PVT__errors = ((IData)(1U) + vlSelfRef.__PVT__errors);
        __Vtemp_10 = VL_TO_STRING_DEREF(vlSelfRef.__PVT__got);
        __Vtemp_11 = VL_TO_STRING_DEREF(VL_NULL_CHECK(__Vtask_check__45__m, "mentor/lab8/tb_lab8.sv", 35)
                                        ->__PVT__outs);
        VL_WRITEF_NX("FAIL %-12s dut=%p model=%p carry %b/%b\n",5
                     , 'S',&(vlSelfRef.__Vtask_check__45__name)
                     , '!',&(__Vtemp_10), '!',&(__Vtemp_11)
                     , '#',1,(IData)(vlSelfRef.__PVT__carry)
                     , '#',1,VL_NULL_CHECK(__Vtask_check__45__m, "mentor/lab8/tb_lab8.sv", 35)
                     ->__PVT__carry);
    } else {
        __Vtemp_12 = VL_TO_STRING_DEREF(vlSelfRef.__PVT__got);
        VL_WRITEF_NX("PASS %-12s outs=%p\n",2, 'S',&(vlSelfRef.__Vtask_check__45__name)
                     , '!',&(__Vtemp_12));
    }
    if ((0U == vlSelfRef.__PVT__errors)) {
        VL_WRITEF_NX("LAB 8: ALL TESTS PASSED\n",0);
    } else {
        VL_WRITEF_NX("LAB 8: %0d FAILED\n",1, '~',32,vlSelfRef.__PVT__errors);
    }
    vlProcess->disableFork();
    VL_FINISH_MT("mentor/lab8/tb_lab8.sv", 53, "");
    vlProcess->state(VlProcess::FINISHED);
    co_return;
}

VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_4__1(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_4__sync) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_4__1\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    IData/*31:0*/ __Vtask___VforkTask_0__49__unnamedblk1_2__DOT____Vrepeat1;
    __Vtask___VforkTask_0__49__unnamedblk1_2__DOT____Vrepeat1 = 0;
    // Body
    __Vfork_4__sync.onKill(vlProcess);
    __Vtask___VforkTask_0__49__unnamedblk1_2__DOT____Vrepeat1 = 0;
    __Vtask___VforkTask_0__49__unnamedblk1_2__DOT____Vrepeat1 = 0x000186a0U;
    while (VL_LTS_III(32, 0U, __Vtask___VforkTask_0__49__unnamedblk1_2__DOT____Vrepeat1)) {
        Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0((&vlSymsp->TOP), 
                                                       "@(posedge tb_lab8.clk)");
        co_await vlSymsp->TOP.__VtrigSched_hbfe7578c__0.trigger(0U, 
                                                                vlProcess, 
                                                                "@(posedge tb_lab8.clk)", 
                                                                "mentor/lab8/tb_lab8.sv", 
                                                                31);
        __Vtask___VforkTask_0__49__unnamedblk1_2__DOT____Vrepeat1 
            = (__Vtask___VforkTask_0__49__unnamedblk1_2__DOT____Vrepeat1 
               - (IData)(1U));
    }
    __Vfork_4__sync.done("mentor/lab8/tb_lab8.sv", 
                         31);
    vlProcess->state(VlProcess::FINISHED);
    co_return;
}

void Vtb_lab8___024root____VbeforeTrig_hb5ae27f7__0(Vtb_lab8___024root* vlSelf, const char* __VeventDescription);

VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_4__0(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_4__sync) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_4__0\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    __Vfork_4__sync.onKill(vlProcess);
    while ((1U & (~ (IData)(vlSelfRef.__PVT__halted)))) {
        Vtb_lab8___024root____VbeforeTrig_hb5ae27f7__0((&vlSymsp->TOP), 
                                                       "@( tb_lab8.halted)");
        co_await vlSymsp->TOP.__VtrigSched_hb5ae27f7__0.trigger(1U, 
                                                                vlProcess, 
                                                                "@( tb_lab8.halted)", 
                                                                "mentor/lab8/tb_lab8.sv", 
                                                                31);
    }
    __Vfork_4__sync.done("mentor/lab8/tb_lab8.sv", 
                         31);
    vlProcess->state(VlProcess::FINISHED);
    co_return;
}

VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_3__1(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_3__sync) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_3__1\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    IData/*31:0*/ __Vtask___VforkTask_0__43__unnamedblk1_2__DOT____Vrepeat1;
    __Vtask___VforkTask_0__43__unnamedblk1_2__DOT____Vrepeat1 = 0;
    // Body
    __Vfork_3__sync.onKill(vlProcess);
    __Vtask___VforkTask_0__43__unnamedblk1_2__DOT____Vrepeat1 = 0;
    __Vtask___VforkTask_0__43__unnamedblk1_2__DOT____Vrepeat1 = 0x000186a0U;
    while (VL_LTS_III(32, 0U, __Vtask___VforkTask_0__43__unnamedblk1_2__DOT____Vrepeat1)) {
        Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0((&vlSymsp->TOP), 
                                                       "@(posedge tb_lab8.clk)");
        co_await vlSymsp->TOP.__VtrigSched_hbfe7578c__0.trigger(0U, 
                                                                vlProcess, 
                                                                "@(posedge tb_lab8.clk)", 
                                                                "mentor/lab8/tb_lab8.sv", 
                                                                31);
        __Vtask___VforkTask_0__43__unnamedblk1_2__DOT____Vrepeat1 
            = (__Vtask___VforkTask_0__43__unnamedblk1_2__DOT____Vrepeat1 
               - (IData)(1U));
    }
    __Vfork_3__sync.done("mentor/lab8/tb_lab8.sv", 
                         31);
    vlProcess->state(VlProcess::FINISHED);
    co_return;
}

VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_3__0(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_3__sync) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_3__0\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    __Vfork_3__sync.onKill(vlProcess);
    while ((1U & (~ (IData)(vlSelfRef.__PVT__halted)))) {
        Vtb_lab8___024root____VbeforeTrig_hb5ae27f7__0((&vlSymsp->TOP), 
                                                       "@( tb_lab8.halted)");
        co_await vlSymsp->TOP.__VtrigSched_hb5ae27f7__0.trigger(1U, 
                                                                vlProcess, 
                                                                "@( tb_lab8.halted)", 
                                                                "mentor/lab8/tb_lab8.sv", 
                                                                31);
    }
    __Vfork_3__sync.done("mentor/lab8/tb_lab8.sv", 
                         31);
    vlProcess->state(VlProcess::FINISHED);
    co_return;
}

VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_2__1(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_2__sync) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_2__1\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    IData/*31:0*/ __Vtask___VforkTask_0__24__unnamedblk1_2__DOT____Vrepeat1;
    __Vtask___VforkTask_0__24__unnamedblk1_2__DOT____Vrepeat1 = 0;
    // Body
    __Vfork_2__sync.onKill(vlProcess);
    __Vtask___VforkTask_0__24__unnamedblk1_2__DOT____Vrepeat1 = 0;
    __Vtask___VforkTask_0__24__unnamedblk1_2__DOT____Vrepeat1 = 0x000186a0U;
    while (VL_LTS_III(32, 0U, __Vtask___VforkTask_0__24__unnamedblk1_2__DOT____Vrepeat1)) {
        Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0((&vlSymsp->TOP), 
                                                       "@(posedge tb_lab8.clk)");
        co_await vlSymsp->TOP.__VtrigSched_hbfe7578c__0.trigger(0U, 
                                                                vlProcess, 
                                                                "@(posedge tb_lab8.clk)", 
                                                                "mentor/lab8/tb_lab8.sv", 
                                                                31);
        __Vtask___VforkTask_0__24__unnamedblk1_2__DOT____Vrepeat1 
            = (__Vtask___VforkTask_0__24__unnamedblk1_2__DOT____Vrepeat1 
               - (IData)(1U));
    }
    __Vfork_2__sync.done("mentor/lab8/tb_lab8.sv", 
                         31);
    vlProcess->state(VlProcess::FINISHED);
    co_return;
}

VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_2__0(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_2__sync) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_2__0\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    __Vfork_2__sync.onKill(vlProcess);
    while ((1U & (~ (IData)(vlSelfRef.__PVT__halted)))) {
        Vtb_lab8___024root____VbeforeTrig_hb5ae27f7__0((&vlSymsp->TOP), 
                                                       "@( tb_lab8.halted)");
        co_await vlSymsp->TOP.__VtrigSched_hb5ae27f7__0.trigger(1U, 
                                                                vlProcess, 
                                                                "@( tb_lab8.halted)", 
                                                                "mentor/lab8/tb_lab8.sv", 
                                                                31);
    }
    __Vfork_2__sync.done("mentor/lab8/tb_lab8.sv", 
                         31);
    vlProcess->state(VlProcess::FINISHED);
    co_return;
}

VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_1__1(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_1__sync) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_1__1\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    IData/*31:0*/ __Vtask___VforkTask_0__10__unnamedblk1_2__DOT____Vrepeat1;
    __Vtask___VforkTask_0__10__unnamedblk1_2__DOT____Vrepeat1 = 0;
    // Body
    __Vfork_1__sync.onKill(vlProcess);
    __Vtask___VforkTask_0__10__unnamedblk1_2__DOT____Vrepeat1 = 0;
    __Vtask___VforkTask_0__10__unnamedblk1_2__DOT____Vrepeat1 = 0x000186a0U;
    while (VL_LTS_III(32, 0U, __Vtask___VforkTask_0__10__unnamedblk1_2__DOT____Vrepeat1)) {
        Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0((&vlSymsp->TOP), 
                                                       "@(posedge tb_lab8.clk)");
        co_await vlSymsp->TOP.__VtrigSched_hbfe7578c__0.trigger(0U, 
                                                                vlProcess, 
                                                                "@(posedge tb_lab8.clk)", 
                                                                "mentor/lab8/tb_lab8.sv", 
                                                                31);
        __Vtask___VforkTask_0__10__unnamedblk1_2__DOT____Vrepeat1 
            = (__Vtask___VforkTask_0__10__unnamedblk1_2__DOT____Vrepeat1 
               - (IData)(1U));
    }
    __Vfork_1__sync.done("mentor/lab8/tb_lab8.sv", 
                         31);
    vlProcess->state(VlProcess::FINISHED);
    co_return;
}

VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_1__0(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess, VlForkSync __Vfork_1__sync) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0____Vfork_1__0\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    __Vfork_1__sync.onKill(vlProcess);
    while ((1U & (~ (IData)(vlSelfRef.__PVT__halted)))) {
        Vtb_lab8___024root____VbeforeTrig_hb5ae27f7__0((&vlSymsp->TOP), 
                                                       "@( tb_lab8.halted)");
        co_await vlSymsp->TOP.__VtrigSched_hb5ae27f7__0.trigger(1U, 
                                                                vlProcess, 
                                                                "@( tb_lab8.halted)", 
                                                                "mentor/lab8/tb_lab8.sv", 
                                                                31);
    }
    __Vfork_1__sync.done("mentor/lab8/tb_lab8.sv", 
                         31);
    vlProcess->state(VlProcess::FINISHED);
    co_return;
}

VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__1(Vtb_lab8_tb_lab8* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__1\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    while (VL_LIKELY(!vlSymsp->_vm_contextp__->gotFinish())) {
        co_await vlSymsp->TOP.__VdlySched.delay(5ULL, 
                                                nullptr, 
                                                "mentor/lab8/tb_lab8.sv", 
                                                17);
        vlSelfRef.__PVT__clk = (1U & (~ (IData)(vlSelfRef.__PVT__clk)));
    }
    co_return;
}

void Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__0(Vtb_lab8_tb_lab8* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__0\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.__VdlySet__dut__DOT__u_ram__DOT__mem__v0 = 0U;
    if (vlSelfRef.__PVT__out_valid) {
        vlSelfRef.__PVT__got.push_back(vlSelfRef.__PVT__out_data);
    }
    if (vlSelfRef.__PVT__dut__DOT__we) {
        vlSelfRef.__VdlyVal__dut__DOT__u_ram__DOT__mem__v0 
            = vlSelfRef.__PVT__dut__DOT__wdata;
        vlSelfRef.__VdlyDim0__dut__DOT__u_ram__DOT__mem__v0 
            = vlSelfRef.__PVT__dut__DOT__addr;
        vlSelfRef.__VdlySet__dut__DOT__u_ram__DOT__mem__v0 = 1U;
    }
}

void Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__1(Vtb_lab8_tb_lab8* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__1\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    CData/*2:0*/ __Vdly__dut__DOT__u_core__DOT__state;
    __Vdly__dut__DOT__u_core__DOT__state = 0;
    CData/*7:0*/ __Vdly__dut__DOT__u_core__DOT__pc;
    __Vdly__dut__DOT__u_core__DOT__pc = 0;
    CData/*7:0*/ __Vdly__dut__DOT__u_core__DOT__a;
    __Vdly__dut__DOT__u_core__DOT__a = 0;
    CData/*7:0*/ __Vdly__dut__DOT__u_core__DOT__b;
    __Vdly__dut__DOT__u_core__DOT__b = 0;
    CData/*7:0*/ __Vdly__dut__DOT__u_core__DOT__d;
    __Vdly__dut__DOT__u_core__DOT__d = 0;
    // Body
    __Vdly__dut__DOT__u_core__DOT__b = vlSelfRef.__PVT__dut__DOT__u_core__DOT__b;
    __Vdly__dut__DOT__u_core__DOT__d = vlSelfRef.__PVT__dut__DOT__u_core__DOT__d;
    __Vdly__dut__DOT__u_core__DOT__pc = vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc;
    __Vdly__dut__DOT__u_core__DOT__a = vlSelfRef.__PVT__dut__DOT__u_core__DOT__a;
    __Vdly__dut__DOT__u_core__DOT__state = vlSelfRef.__PVT__dut__DOT__u_core__DOT__state;
    if (vlSelfRef.__PVT__rst_n) {
        vlSelfRef.__PVT__out_valid = 0U;
        if ((4U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))) {
            if ((2U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))) {
                if ((1U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))) {
                    __Vdly__dut__DOT__u_core__DOT__state = 7U;
                } else {
                    __Vdly__dut__DOT__u_core__DOT__pc 
                        = (0x000000ffU & ((IData)(1U) 
                                          + (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)));
                    __Vdly__dut__DOT__u_core__DOT__state = 0U;
                }
            } else if ((1U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))) {
                __Vdly__dut__DOT__u_core__DOT__pc = 
                    (0x000000ffU & ((IData)(1U) + (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)));
                if ((0U == (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                    __Vdly__dut__DOT__u_core__DOT__a 
                        = vlSelfRef.__PVT__dut__DOT__rdata;
                } else if ((1U == (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                    __Vdly__dut__DOT__u_core__DOT__b 
                        = vlSelfRef.__PVT__dut__DOT__rdata;
                } else if ((2U == (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                    __Vdly__dut__DOT__u_core__DOT__d 
                        = vlSelfRef.__PVT__dut__DOT__rdata;
                } else {
                    vlSelfRef.__PVT__out_data = vlSelfRef.__PVT__dut__DOT__rdata;
                    vlSelfRef.__PVT__out_valid = 1U;
                }
                __Vdly__dut__DOT__u_core__DOT__state = 0U;
            } else {
                __Vdly__dut__DOT__u_core__DOT__state = 5U;
            }
        } else if ((2U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))) {
            if ((1U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))) {
                vlSelfRef.__PVT__dut__DOT__u_core__DOT__ar 
                    = vlSelfRef.__PVT__dut__DOT__rdata;
                if ((7U == (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                    __Vdly__dut__DOT__u_core__DOT__pc 
                        = (0x000000ffU & ((0U != (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__d))
                                           ? (IData)(vlSelfRef.__PVT__dut__DOT__rdata)
                                           : ((IData)(1U) 
                                              + (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc))));
                    __Vdly__dut__DOT__u_core__DOT__state = 0U;
                } else {
                    __Vdly__dut__DOT__u_core__DOT__state 
                        = (((3U == (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir)) 
                            | (4U == (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir)))
                            ? 6U : 4U);
                }
            } else if ((0x00000080U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                vlSelfRef.__PVT__halted = 1U;
                vlSelfRef.__PVT__illegal = 1U;
                __Vdly__dut__DOT__u_core__DOT__state = 7U;
            } else if ((0x00000040U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                vlSelfRef.__PVT__halted = 1U;
                vlSelfRef.__PVT__illegal = 1U;
                __Vdly__dut__DOT__u_core__DOT__state = 7U;
            } else if ((0x00000020U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                vlSelfRef.__PVT__halted = 1U;
                vlSelfRef.__PVT__illegal = 1U;
                __Vdly__dut__DOT__u_core__DOT__state = 7U;
            } else if ((0x00000010U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                vlSelfRef.__PVT__halted = 1U;
                vlSelfRef.__PVT__illegal = 1U;
                __Vdly__dut__DOT__u_core__DOT__state = 7U;
            } else if ((8U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                if ((4U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                    vlSelfRef.__PVT__halted = 1U;
                    vlSelfRef.__PVT__illegal = 1U;
                    __Vdly__dut__DOT__u_core__DOT__state = 7U;
                } else if ((2U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                    vlSelfRef.__PVT__halted = 1U;
                    vlSelfRef.__PVT__illegal = 1U;
                    __Vdly__dut__DOT__u_core__DOT__state = 7U;
                } else if ((1U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                    vlSelfRef.__PVT__halted = 1U;
                    __Vdly__dut__DOT__u_core__DOT__state = 7U;
                } else {
                    __Vdly__dut__DOT__u_core__DOT__pc 
                        = (0x000000ffU & ((IData)(1U) 
                                          + (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)));
                    __Vdly__dut__DOT__u_core__DOT__state = 3U;
                }
            } else if ((4U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                if ((2U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                    if ((1U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                        __Vdly__dut__DOT__u_core__DOT__pc 
                            = (0x000000ffU & ((IData)(1U) 
                                              + (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)));
                        __Vdly__dut__DOT__u_core__DOT__state = 3U;
                    } else {
                        __Vdly__dut__DOT__u_core__DOT__d 
                            = (0x000000ffU & ((IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__d) 
                                              - (IData)(1U)));
                        __Vdly__dut__DOT__u_core__DOT__pc 
                            = (0x000000ffU & ((IData)(1U) 
                                              + (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)));
                        __Vdly__dut__DOT__u_core__DOT__state = 0U;
                    }
                } else if ((1U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir))) {
                    __Vdly__dut__DOT__u_core__DOT__pc 
                        = (0x000000ffU & ((IData)(1U) 
                                          + (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)));
                    vlSelfRef.__PVT__carry = (1U & 
                                              (((IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__a) 
                                                + (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__b)) 
                                               >> 8U));
                    __Vdly__dut__DOT__u_core__DOT__state = 0U;
                    vlSelfRef.__PVT__dut__DOT__u_core__DOT__c 
                        = (0x000000ffU & ((IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__a) 
                                          + (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__b)));
                } else {
                    __Vdly__dut__DOT__u_core__DOT__pc 
                        = (0x000000ffU & ((IData)(1U) 
                                          + (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)));
                    __Vdly__dut__DOT__u_core__DOT__state = 3U;
                }
            } else {
                __Vdly__dut__DOT__u_core__DOT__pc = 
                    (0x000000ffU & ((IData)(1U) + (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)));
                __Vdly__dut__DOT__u_core__DOT__state = 3U;
            }
        } else if ((1U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))) {
            vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir 
                = vlSelfRef.__PVT__dut__DOT__rdata;
            __Vdly__dut__DOT__u_core__DOT__state = 2U;
        } else {
            __Vdly__dut__DOT__u_core__DOT__state = 1U;
        }
    } else {
        __Vdly__dut__DOT__u_core__DOT__pc = 0U;
        __Vdly__dut__DOT__u_core__DOT__state = 0U;
        vlSelfRef.__PVT__dut__DOT__u_core__DOT__ar = 0U;
        vlSelfRef.__PVT__dut__DOT__u_core__DOT__ir = 0U;
        __Vdly__dut__DOT__u_core__DOT__a = 0U;
        __Vdly__dut__DOT__u_core__DOT__b = 0U;
        vlSelfRef.__PVT__dut__DOT__u_core__DOT__c = 0U;
        __Vdly__dut__DOT__u_core__DOT__d = 0U;
        vlSelfRef.__PVT__out_data = 0U;
        vlSelfRef.__PVT__out_valid = 0U;
        vlSelfRef.__PVT__halted = 0U;
        vlSelfRef.__PVT__illegal = 0U;
        vlSelfRef.__PVT__carry = 0U;
    }
    vlSelfRef.__PVT__dut__DOT__u_core__DOT__b = __Vdly__dut__DOT__u_core__DOT__b;
    vlSelfRef.__PVT__dut__DOT__u_core__DOT__d = __Vdly__dut__DOT__u_core__DOT__d;
    vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc = __Vdly__dut__DOT__u_core__DOT__pc;
    vlSelfRef.__PVT__dut__DOT__u_core__DOT__a = __Vdly__dut__DOT__u_core__DOT__a;
    vlSelfRef.__PVT__dut__DOT__u_core__DOT__state = __Vdly__dut__DOT__u_core__DOT__state;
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
        }
    }
}

void Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__2(Vtb_lab8_tb_lab8* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__2\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.__PVT__dut__DOT__rdata = vlSelfRef.__PVT__dut__DOT__u_ram__DOT__mem
        [vlSelfRef.__PVT__dut__DOT__addr];
    if (vlSelfRef.__VdlySet__dut__DOT__u_ram__DOT__mem__v0) {
        vlSelfRef.__PVT__dut__DOT__u_ram__DOT__mem[vlSelfRef.__VdlyDim0__dut__DOT__u_ram__DOT__mem__v0] 
            = vlSelfRef.__VdlyVal__dut__DOT__u_ram__DOT__mem__v0;
    }
}

void Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__3(Vtb_lab8_tb_lab8* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+      Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__3\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.__PVT__dut__DOT__addr = (0x000000ffU 
                                       & ((4U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))
                                           ? ((2U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))
                                               ? ((1U 
                                                   & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))
                                                   ? (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)
                                                   : (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ar))
                                               : ((1U 
                                                   & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))
                                                   ? (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)
                                                   : (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__ar)))
                                           : ((2U & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))
                                               ? ((1U 
                                                   & (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__state))
                                                   ? (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)
                                                   : 
                                                  ((IData)(1U) 
                                                   + (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc)))
                                               : (IData)(vlSelfRef.__PVT__dut__DOT__u_core__DOT__pc))));
}
