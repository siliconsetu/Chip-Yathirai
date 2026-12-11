// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vtb_lab8.h for the primary calling header

#ifndef VERILATED_VTB_LAB8_TB_LAB8_H_
#define VERILATED_VTB_LAB8_TB_LAB8_H_  // guard

#include "verilated.h"
#include "verilated_timing.h"
#include "verilated_random.h"
class Vtb_lab8_cpu8_pkg__03a__03acpu8_iss;
class Vtb_lab8_tb_lab8__03a__03aasm;


class Vtb_lab8__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vtb_lab8_tb_lab8 final {
  public:

    // DESIGN SPECIFIC STATE
    CData/*0:0*/ __PVT__clk;
    CData/*0:0*/ __PVT__rst_n;
    CData/*7:0*/ __PVT__out_data;
    CData/*0:0*/ __PVT__out_valid;
    CData/*0:0*/ __PVT__halted;
    CData/*0:0*/ __PVT__illegal;
    CData/*0:0*/ __PVT__carry;
    CData/*7:0*/ __PVT__dut__DOT__addr;
    CData/*7:0*/ __PVT__dut__DOT__wdata;
    CData/*7:0*/ __PVT__dut__DOT__rdata;
    CData/*0:0*/ __PVT__dut__DOT__we;
    CData/*2:0*/ __PVT__dut__DOT__u_core__DOT__state;
    CData/*7:0*/ __PVT__dut__DOT__u_core__DOT__pc;
    CData/*7:0*/ __PVT__dut__DOT__u_core__DOT__ar;
    CData/*7:0*/ __PVT__dut__DOT__u_core__DOT__ir;
    CData/*7:0*/ __PVT__dut__DOT__u_core__DOT__a;
    CData/*7:0*/ __PVT__dut__DOT__u_core__DOT__b;
    CData/*7:0*/ __PVT__dut__DOT__u_core__DOT__c;
    CData/*7:0*/ __PVT__dut__DOT__u_core__DOT__d;
    CData/*7:0*/ __VdlyVal__dut__DOT__u_ram__DOT__mem__v0;
    CData/*7:0*/ __VdlyDim0__dut__DOT__u_ram__DOT__mem__v0;
    CData/*0:0*/ __VdlySet__dut__DOT__u_ram__DOT__mem__v0;
    IData/*31:0*/ __PVT__errors;
    VlUnpacked<CData/*7:0*/, 256> __PVT__dut__DOT__u_ram__DOT__mem;
    VlQueue<CData/*7:0*/> __PVT__got;
    std::string __Vtask_check__6__name;
    std::string __Vtask_check__20__name;
    std::string __Vtask_check__39__name;
    std::string __Vtask_check__45__name;
    VlClassRef<Vtb_lab8_tb_lab8__03a__03aasm> __PVT__unnamedblk2__DOT__p;

    // INTERNAL VARIABLES
    Vtb_lab8__Syms* vlSymsp;
    const char* vlNamep;

    // CONSTRUCTORS
    Vtb_lab8_tb_lab8();
    ~Vtb_lab8_tb_lab8();
    void ctor(Vtb_lab8__Syms* symsp, const char* namep);
    void dtor();
    VL_UNCOPYABLE(Vtb_lab8_tb_lab8);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


#endif  // guard
