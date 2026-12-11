// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vtb_lab8.h for the primary calling header

#ifndef VERILATED_VTB_LAB8_TB_LAB8__03A__03AASM__VCLPKG_H_
#define VERILATED_VTB_LAB8_TB_LAB8__03A__03AASM__VCLPKG_H_  // guard

#include "verilated.h"
#include "verilated_timing.h"
#include "verilated_random.h"


class Vtb_lab8__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vtb_lab8_tb_lab8__03a__03aasm__Vclpkg final {
  public:

    // INTERNAL VARIABLES
    Vtb_lab8__Syms* vlSymsp;
    const char* vlNamep;

    // CONSTRUCTORS
    Vtb_lab8_tb_lab8__03a__03aasm__Vclpkg();
    ~Vtb_lab8_tb_lab8__03a__03aasm__Vclpkg();
    void ctor(Vtb_lab8__Syms* symsp, const char* namep);
    void dtor();
    VL_UNCOPYABLE(Vtb_lab8_tb_lab8__03a__03aasm__Vclpkg);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


class Vtb_lab8__Syms;

class Vtb_lab8_tb_lab8__03a__03aasm : public virtual VlClass {
  public:

    // DESIGN SPECIFIC STATE
    IData/*31:0*/ __PVT__pc;
    VlUnpacked<CData/*7:0*/, 256> __PVT__image;

    // INTERNAL METHODS
    virtual const char* typeName() const { return "tb_lab8::asm"; }
    VlClass* clone() const { return new Vtb_lab8_tb_lab8__03a__03aasm(*this); }
    void __VnoInFunc_data(Vtb_lab8__Syms* __restrict vlSymsp, CData/*7:0*/ adr, CData/*7:0*/ v);
    void __VnoInFunc_op1(Vtb_lab8__Syms* __restrict vlSymsp, CData/*7:0*/ o);
    void __VnoInFunc_op2(Vtb_lab8__Syms* __restrict vlSymsp, CData/*7:0*/ o, CData/*7:0*/ x);
  private:
    void _ctor_var_reset(Vtb_lab8__Syms* __restrict vlSymsp);
  public:
    Vtb_lab8_tb_lab8__03a__03aasm() = default;
    void init(Vtb_lab8__Syms* __restrict vlSymsp);
    virtual std::string to_string() const;
    std::string to_string_middle() const;
    ~Vtb_lab8_tb_lab8__03a__03aasm() {}
};


#endif  // guard
