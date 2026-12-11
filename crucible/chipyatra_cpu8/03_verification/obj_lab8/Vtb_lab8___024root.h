// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vtb_lab8.h for the primary calling header

#ifndef VERILATED_VTB_LAB8___024ROOT_H_
#define VERILATED_VTB_LAB8___024ROOT_H_  // guard

#include "verilated.h"
#include "verilated_timing.h"
#include "verilated_random.h"
class Vtb_lab8_cpu8_pkg;
class Vtb_lab8_cpu8_pkg__03a__03acpu8_iss__Vclpkg;
class Vtb_lab8_cpu8_pkg__03a__03acpu8_program__Vclpkg;
class Vtb_lab8_tb_lab8;
class Vtb_lab8_tb_lab8__03a__03aasm__Vclpkg;


class Vtb_lab8__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vtb_lab8___024root final {
  public:
    // CELLS
    Vtb_lab8_tb_lab8* __PVT__tb_lab8;
    Vtb_lab8_cpu8_pkg* __PVT__cpu8_pkg;
    Vtb_lab8_tb_lab8__03a__03aasm__Vclpkg* tb_lab8__03a__03aasm__Vclpkg;
    Vtb_lab8_cpu8_pkg__03a__03acpu8_iss__Vclpkg* cpu8_pkg__03a__03acpu8_iss__Vclpkg;
    Vtb_lab8_cpu8_pkg__03a__03acpu8_program__Vclpkg* cpu8_pkg__03a__03acpu8_program__Vclpkg;

    // DESIGN SPECIFIC STATE
    CData/*0:0*/ __VstlFirstIteration;
    CData/*0:0*/ __VstlPhaseResult;
    CData/*0:0*/ __Vtrigprevexpr___TOP__tb_lab8____PVT__clk__0;
    CData/*0:0*/ __Vtrigprevexpr___TOP__tb_lab8____PVT__rst_n__0;
    CData/*0:0*/ __Vtrigprevexpr___TOP__tb_lab8____PVT__halted__0;
    CData/*0:0*/ __VactPhaseResult;
    CData/*0:0*/ __VinactPhaseResult;
    CData/*0:0*/ __VnbaPhaseResult;
    IData/*31:0*/ __VactIterCount;
    IData/*31:0*/ __VinactIterCount;
    IData/*31:0*/ __Vi;
    VlUnpacked<QData/*63:0*/, 1> __VstlTriggered;
    VlUnpacked<QData/*63:0*/, 1> __VactTriggered;
    VlUnpacked<QData/*63:0*/, 1> __VactTriggeredAcc;
    VlUnpacked<QData/*63:0*/, 1> __VnbaTriggered;
    VlDelayScheduler __VdlySched;
    VlTriggerScheduler __VtrigSched_hbfe7578c__0;
    VlTriggerScheduler __VtrigSched_hbfe7545e__0;
    VlTriggerScheduler __VtrigSched_hb5ae27f7__0;

    // INTERNAL VARIABLES
    Vtb_lab8__Syms* vlSymsp;
    const char* vlNamep;

    // CONSTRUCTORS
    Vtb_lab8___024root(Vtb_lab8__Syms* symsp, const char* namep);
    ~Vtb_lab8___024root();
    VL_UNCOPYABLE(Vtb_lab8___024root);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


#endif  // guard
