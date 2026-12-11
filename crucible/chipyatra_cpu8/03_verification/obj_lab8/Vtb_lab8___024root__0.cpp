// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_lab8.h for the primary calling header

#include "Vtb_lab8__pch.h"

VL_ATTR_COLD void Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8(Vtb_lab8_tb_lab8* vlSelf);
VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0(Vtb_lab8_tb_lab8* vlSelf, VlProcessRef vlProcess);
VlCoroutine Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__1(Vtb_lab8_tb_lab8* vlSelf);

void Vtb_lab8___024root___eval_initial(Vtb_lab8___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root___eval_initial\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8((&vlSymsp->TOP__tb_lab8));
    Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__0((&vlSymsp->TOP__tb_lab8), std::make_shared<VlProcess>());
    Vtb_lab8_tb_lab8___eval_initial__TOP__tb_lab8__Vtiming__1((&vlSymsp->TOP__tb_lab8));
}

void Vtb_lab8___024root___eval_triggers_vec__act(Vtb_lab8___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root___eval_triggers_vec__act\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.__VactTriggered[0U] = (QData)((IData)(
                                                    ((vlSelfRef.__VdlySched.awaitingCurrentTime() 
                                                      << 4U) 
                                                     | (((((IData)(vlSymsp->TOP__tb_lab8.__PVT__halted) 
                                                           != (IData)(vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__halted__0)) 
                                                          << 3U) 
                                                         | (((~ (IData)(vlSymsp->TOP__tb_lab8.__PVT__clk)) 
                                                             & (IData)(vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__clk__0)) 
                                                            << 2U)) 
                                                        | ((((~ (IData)(vlSymsp->TOP__tb_lab8.__PVT__rst_n)) 
                                                             & (IData)(vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__rst_n__0)) 
                                                            << 1U) 
                                                           | ((IData)(vlSymsp->TOP__tb_lab8.__PVT__clk) 
                                                              & (~ (IData)(vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__clk__0))))))));
    vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__clk__0 
        = vlSymsp->TOP__tb_lab8.__PVT__clk;
    vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__rst_n__0 
        = vlSymsp->TOP__tb_lab8.__PVT__rst_n;
    vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__halted__0 
        = vlSymsp->TOP__tb_lab8.__PVT__halted;
}

bool Vtb_lab8___024root___trigger_anySet__act(const VlUnpacked<QData/*63:0*/, 1> &in) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root___trigger_anySet__act\n"); );
    // Locals
    IData/*31:0*/ n;
    // Body
    n = 0U;
    do {
        if (in[n]) {
            return (1U);
        }
        n = ((IData)(1U) + n);
    } while ((1U > n));
    return (0U);
}

void Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__0(Vtb_lab8_tb_lab8* vlSelf);
void Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__1(Vtb_lab8_tb_lab8* vlSelf);
void Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__2(Vtb_lab8_tb_lab8* vlSelf);
void Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__3(Vtb_lab8_tb_lab8* vlSelf);

void Vtb_lab8___024root___eval_nba(Vtb_lab8___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root___eval_nba\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1ULL & vlSelfRef.__VnbaTriggered[0U])) {
        Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__0((&vlSymsp->TOP__tb_lab8));
    }
    if ((3ULL & vlSelfRef.__VnbaTriggered[0U])) {
        Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__1((&vlSymsp->TOP__tb_lab8));
    }
    if ((1ULL & vlSelfRef.__VnbaTriggered[0U])) {
        Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__2((&vlSymsp->TOP__tb_lab8));
    }
    if ((3ULL & vlSelfRef.__VnbaTriggered[0U])) {
        Vtb_lab8_tb_lab8___nba_sequent__TOP__tb_lab8__3((&vlSymsp->TOP__tb_lab8));
    }
}

void Vtb_lab8___024root___timing_ready(Vtb_lab8___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root___timing_ready\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1ULL & vlSelfRef.__VactTriggered[0U])) {
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready("@(posedge tb_lab8.clk)");
    }
    if ((4ULL & vlSelfRef.__VactTriggered[0U])) {
        vlSelfRef.__VtrigSched_hbfe7545e__0.ready("@(negedge tb_lab8.clk)");
    }
    if ((8ULL & vlSelfRef.__VactTriggered[0U])) {
        vlSelfRef.__VtrigSched_hb5ae27f7__0.ready("@( tb_lab8.halted)");
    }
}

void Vtb_lab8___024root___timing_resume(Vtb_lab8___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root___timing_resume\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.__VtrigSched_hbfe7578c__0.moveToResumeQueue(
                                                          "@(posedge tb_lab8.clk)");
    vlSelfRef.__VtrigSched_hbfe7545e__0.moveToResumeQueue(
                                                          "@(negedge tb_lab8.clk)");
    vlSelfRef.__VtrigSched_hb5ae27f7__0.moveToResumeQueue(
                                                          "@( tb_lab8.halted)");
    vlSelfRef.__VtrigSched_hbfe7578c__0.resume("@(posedge tb_lab8.clk)");
    vlSelfRef.__VtrigSched_hbfe7545e__0.resume("@(negedge tb_lab8.clk)");
    vlSelfRef.__VtrigSched_hb5ae27f7__0.resume("@( tb_lab8.halted)");
    if ((0x0000000000000010ULL & vlSelfRef.__VactTriggered[0U])) {
        vlSelfRef.__VdlySched.resume();
    }
}

void Vtb_lab8___024root___trigger_orInto__act_vec_vec(VlUnpacked<QData/*63:0*/, 1> &out, const VlUnpacked<QData/*63:0*/, 1> &in) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root___trigger_orInto__act_vec_vec\n"); );
    // Locals
    IData/*31:0*/ n;
    // Body
    n = 0U;
    do {
        out[n] = (out[n] | in[n]);
        n = ((IData)(1U) + n);
    } while ((0U >= n));
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_lab8___024root___dump_triggers__act(const VlUnpacked<QData/*63:0*/, 1> &triggers, const std::string &tag);
#endif  // VL_DEBUG

bool Vtb_lab8___024root___eval_phase__act(Vtb_lab8___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root___eval_phase__act\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    CData/*0:0*/ __VactExecute;
    // Body
    Vtb_lab8___024root___eval_triggers_vec__act(vlSelf);
    Vtb_lab8___024root___timing_ready(vlSelf);
    Vtb_lab8___024root___trigger_orInto__act_vec_vec(vlSelfRef.__VactTriggered, vlSelfRef.__VactTriggeredAcc);
#ifdef VL_DEBUG
    if (VL_UNLIKELY(vlSymsp->_vm_contextp__->debug())) {
        Vtb_lab8___024root___dump_triggers__act(vlSelfRef.__VactTriggered, "act"s);
    }
#endif
    Vtb_lab8___024root___trigger_orInto__act_vec_vec(vlSelfRef.__VnbaTriggered, vlSelfRef.__VactTriggered);
    __VactExecute = Vtb_lab8___024root___trigger_anySet__act(vlSelfRef.__VactTriggered);
    if (__VactExecute) {
        vlSelfRef.__VactTriggeredAcc.fill(0ULL);
        Vtb_lab8___024root___timing_resume(vlSelf);
    }
    return (__VactExecute);
}

bool Vtb_lab8___024root___eval_phase__inact(Vtb_lab8___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root___eval_phase__inact\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    CData/*0:0*/ __VinactExecute;
    // Body
    __VinactExecute = vlSelfRef.__VdlySched.awaitingZeroDelay();
    if (__VinactExecute) {
        VL_FATAL_MT("mentor/lab8/tb_lab8.sv", 4, "", "ZERODLY: Design Verilated with '--no-sched-zero-delay', but #0 delay executed at runtime");
    }
    return (__VinactExecute);
}

void Vtb_lab8___024root___trigger_clear__act(VlUnpacked<QData/*63:0*/, 1> &out) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root___trigger_clear__act\n"); );
    // Locals
    IData/*31:0*/ n;
    // Body
    n = 0U;
    do {
        out[n] = 0ULL;
        n = ((IData)(1U) + n);
    } while ((1U > n));
}

bool Vtb_lab8___024root___eval_phase__nba(Vtb_lab8___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root___eval_phase__nba\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    CData/*0:0*/ __VnbaExecute;
    // Body
    __VnbaExecute = Vtb_lab8___024root___trigger_anySet__act(vlSelfRef.__VnbaTriggered);
    if (__VnbaExecute) {
        Vtb_lab8___024root___eval_nba(vlSelf);
        Vtb_lab8___024root___trigger_clear__act(vlSelfRef.__VnbaTriggered);
    }
    return (__VnbaExecute);
}

void Vtb_lab8___024root___eval(Vtb_lab8___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root___eval\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    IData/*31:0*/ __VnbaIterCount;
    // Body
    __VnbaIterCount = 0U;
    do {
        if (VL_UNLIKELY(((0x00002710U < __VnbaIterCount)))) {
#ifdef VL_DEBUG
            Vtb_lab8___024root___dump_triggers__act(vlSelfRef.__VnbaTriggered, "nba"s);
#endif
            VL_FATAL_MT("mentor/lab8/tb_lab8.sv", 4, "", "DIDNOTCONVERGE: NBA region did not converge after '--converge-limit' of 10000 tries");
        }
        __VnbaIterCount = ((IData)(1U) + __VnbaIterCount);
        vlSelfRef.__VinactIterCount = 0U;
        do {
            if (VL_UNLIKELY(((0x00002710U < vlSelfRef.__VinactIterCount)))) {
                VL_FATAL_MT("mentor/lab8/tb_lab8.sv", 4, "", "DIDNOTCONVERGE: Inactive region did not converge after '--converge-limit' of 10000 tries");
            }
            vlSelfRef.__VinactIterCount = ((IData)(1U) 
                                           + vlSelfRef.__VinactIterCount);
            vlSelfRef.__VactIterCount = 0U;
            do {
                if (VL_UNLIKELY(((0x00002710U < vlSelfRef.__VactIterCount)))) {
#ifdef VL_DEBUG
                    Vtb_lab8___024root___dump_triggers__act(vlSelfRef.__VactTriggered, "act"s);
#endif
                    VL_FATAL_MT("mentor/lab8/tb_lab8.sv", 4, "", "DIDNOTCONVERGE: Active region did not converge after '--converge-limit' of 10000 tries");
                }
                vlSelfRef.__VactIterCount = ((IData)(1U) 
                                             + vlSelfRef.__VactIterCount);
                vlSelfRef.__VactPhaseResult = Vtb_lab8___024root___eval_phase__act(vlSelf);
            } while (vlSelfRef.__VactPhaseResult);
            vlSelfRef.__VinactPhaseResult = Vtb_lab8___024root___eval_phase__inact(vlSelf);
        } while (vlSelfRef.__VinactPhaseResult);
        vlSelfRef.__VnbaPhaseResult = Vtb_lab8___024root___eval_phase__nba(vlSelf);
    } while (vlSelfRef.__VnbaPhaseResult);
}

void Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0(Vtb_lab8___024root* vlSelf, const char* __VeventDescription) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root____VbeforeTrig_hbfe7578c__0\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    VlUnpacked<QData/*63:0*/, 1> __VTmp;
    // Body
    __VTmp[0U] = (QData)((IData)(((((~ (IData)(vlSymsp->TOP__tb_lab8.__PVT__clk)) 
                                    & (IData)(vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__clk__0)) 
                                   << 2U) | ((IData)(vlSymsp->TOP__tb_lab8.__PVT__clk) 
                                             & (~ (IData)(vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__clk__0))))));
    vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__clk__0 
        = vlSymsp->TOP__tb_lab8.__PVT__clk;
    if ((1ULL & __VTmp[0U])) {
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
    }
    if ((4ULL & __VTmp[0U])) {
        vlSelfRef.__VtrigSched_hbfe7545e__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7545e__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7545e__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7545e__0.ready(__VeventDescription);
    }
    vlSelfRef.__VactTriggeredAcc[0U] = (vlSelfRef.__VactTriggeredAcc[0U] 
                                        | __VTmp[0U]);
}

void Vtb_lab8___024root____VbeforeTrig_hbfe7545e__0(Vtb_lab8___024root* vlSelf, const char* __VeventDescription) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root____VbeforeTrig_hbfe7545e__0\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    VlUnpacked<QData/*63:0*/, 1> __VTmp;
    // Body
    __VTmp[0U] = (QData)((IData)(((((~ (IData)(vlSymsp->TOP__tb_lab8.__PVT__clk)) 
                                    & (IData)(vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__clk__0)) 
                                   << 2U) | ((IData)(vlSymsp->TOP__tb_lab8.__PVT__clk) 
                                             & (~ (IData)(vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__clk__0))))));
    vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__clk__0 
        = vlSymsp->TOP__tb_lab8.__PVT__clk;
    if ((1ULL & __VTmp[0U])) {
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7578c__0.ready(__VeventDescription);
    }
    if ((4ULL & __VTmp[0U])) {
        vlSelfRef.__VtrigSched_hbfe7545e__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7545e__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7545e__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hbfe7545e__0.ready(__VeventDescription);
    }
    vlSelfRef.__VactTriggeredAcc[0U] = (vlSelfRef.__VactTriggeredAcc[0U] 
                                        | __VTmp[0U]);
}

void Vtb_lab8___024root____VbeforeTrig_hb5ae27f7__0(Vtb_lab8___024root* vlSelf, const char* __VeventDescription) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root____VbeforeTrig_hb5ae27f7__0\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    VlUnpacked<QData/*63:0*/, 1> __VTmp;
    // Body
    __VTmp[0U] = (QData)((IData)((((IData)(vlSymsp->TOP__tb_lab8.__PVT__halted) 
                                   != (IData)(vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__halted__0)) 
                                  << 3U)));
    vlSelfRef.__Vtrigprevexpr___TOP__tb_lab8____PVT__halted__0 
        = vlSymsp->TOP__tb_lab8.__PVT__halted;
    if ((8ULL & __VTmp[0U])) {
        vlSelfRef.__VtrigSched_hb5ae27f7__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hb5ae27f7__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hb5ae27f7__0.ready(__VeventDescription);
        vlSelfRef.__VtrigSched_hb5ae27f7__0.ready(__VeventDescription);
    }
    vlSelfRef.__VactTriggeredAcc[0U] = (vlSelfRef.__VactTriggeredAcc[0U] 
                                        | __VTmp[0U]);
}

#ifdef VL_DEBUG
void Vtb_lab8___024root___eval_debug_assertions(Vtb_lab8___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_lab8___024root___eval_debug_assertions\n"); );
    Vtb_lab8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
}
#endif  // VL_DEBUG
