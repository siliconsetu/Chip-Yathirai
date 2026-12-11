// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vtb_lab8.h for the primary calling header

#ifndef VERILATED_VTB_LAB8_CPU8_PKG__03A__03ACPU8_ISS__VCLPKG_H_
#define VERILATED_VTB_LAB8_CPU8_PKG__03A__03ACPU8_ISS__VCLPKG_H_  // guard

#include "verilated.h"
#include "verilated_timing.h"
#include "verilated_random.h"


class Vtb_lab8__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vtb_lab8_cpu8_pkg__03a__03acpu8_iss__Vclpkg final {
  public:

    // INTERNAL VARIABLES
    Vtb_lab8__Syms* vlSymsp;
    const char* vlNamep;

    // CONSTRUCTORS
    Vtb_lab8_cpu8_pkg__03a__03acpu8_iss__Vclpkg();
    ~Vtb_lab8_cpu8_pkg__03a__03acpu8_iss__Vclpkg();
    void ctor(Vtb_lab8__Syms* symsp, const char* namep);
    void dtor();
    VL_UNCOPYABLE(Vtb_lab8_cpu8_pkg__03a__03acpu8_iss__Vclpkg);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


class Vtb_lab8__Syms;

class Vtb_lab8_cpu8_pkg__03a__03acpu8_iss : public virtual VlClass {
  public:

    // DESIGN SPECIFIC STATE
    CData/*7:0*/ __PVT__pc;
    CData/*7:0*/ __PVT__a;
    CData/*7:0*/ __PVT__b;
    CData/*7:0*/ __PVT__c;
    CData/*7:0*/ __PVT__d;
    CData/*0:0*/ __PVT__carry;
    CData/*0:0*/ __PVT__halted;
    CData/*0:0*/ __PVT__illegal;
    VlUnpacked<CData/*7:0*/, 256> __PVT__mem;
    VlQueue<CData/*7:0*/> __PVT__outs;
    VlQueue<CData/*7:0*/> __PVT__trace;
    VlQueue<CData/*0:0*/> __PVT__jnz_taken;
    VlQueue<CData/*7:0*/> __PVT__add_a;
    VlQueue<CData/*7:0*/> __PVT__add_b;

    // INTERNAL METHODS
    virtual const char* typeName() const { return "cpu8_pkg::cpu8_iss"; }
    VlClass* clone() const { return new Vtb_lab8_cpu8_pkg__03a__03acpu8_iss(*this); }
    void __VnoInFunc_load(Vtb_lab8__Syms* __restrict vlSymsp, VlUnpacked<CData/*7:0*/, 256> image);
    void __VnoInFunc_run(Vtb_lab8__Syms* __restrict vlSymsp, IData/*31:0*/ max_steps);
    void __VnoInFunc_step(Vtb_lab8__Syms* __restrict vlSymsp);
  private:
    void _ctor_var_reset(Vtb_lab8__Syms* __restrict vlSymsp);
  public:
    Vtb_lab8_cpu8_pkg__03a__03acpu8_iss() = default;
    void init(Vtb_lab8__Syms* __restrict vlSymsp);
    virtual std::string to_string() const;
    std::string to_string_middle() const;
    ~Vtb_lab8_cpu8_pkg__03a__03acpu8_iss() {}
};


#endif  // guard
