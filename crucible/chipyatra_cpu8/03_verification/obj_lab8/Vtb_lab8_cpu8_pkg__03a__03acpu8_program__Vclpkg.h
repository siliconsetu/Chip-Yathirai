// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vtb_lab8.h for the primary calling header

#ifndef VERILATED_VTB_LAB8_CPU8_PKG__03A__03ACPU8_PROGRAM__VCLPKG_H_
#define VERILATED_VTB_LAB8_CPU8_PKG__03A__03ACPU8_PROGRAM__VCLPKG_H_  // guard

#include "verilated.h"
#include "verilated_timing.h"
#include "verilated_random.h"


class Vtb_lab8__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vtb_lab8_cpu8_pkg__03a__03acpu8_program__Vclpkg final {
  public:

    // INTERNAL VARIABLES
    Vtb_lab8__Syms* vlSymsp;
    const char* vlNamep;

    // CONSTRUCTORS
    Vtb_lab8_cpu8_pkg__03a__03acpu8_program__Vclpkg();
    ~Vtb_lab8_cpu8_pkg__03a__03acpu8_program__Vclpkg();
    void ctor(Vtb_lab8__Syms* symsp, const char* namep);
    void dtor();
    VL_UNCOPYABLE(Vtb_lab8_cpu8_pkg__03a__03acpu8_program__Vclpkg);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


class Vtb_lab8__Syms;

class Vtb_lab8_cpu8_pkg__03a__03acpu8_program : public virtual VlClass {
  public:

    // DESIGN SPECIFIC STATE
    IData/*31:0*/ __PVT__n;
    VlUnpacked<CData/*7:0*/, 128> __PVT__data;
    VlUnpacked<CData/*7:0*/, 256> __PVT__image;
    VlQueue<CData/*7:0*/> __PVT__ops;
    VlQueue<CData/*7:0*/> __PVT__opnd;
    VlRandomizer __PVT__constraint;

    // INTERNAL METHODS
    virtual const char* typeName() const { return "cpu8_pkg::cpu8_program"; }
    VlClass* clone() const { return new Vtb_lab8_cpu8_pkg__03a__03acpu8_program(*this); }
    void __VnoInFunc_c_len_resize_constrained_array(Vtb_lab8__Syms* __restrict vlSymsp);
    void __VnoInFunc_post_randomize(Vtb_lab8__Syms* __restrict vlSymsp);
  private:
    void _ctor_var_reset(Vtb_lab8__Syms* __restrict vlSymsp);
  public:
    Vtb_lab8_cpu8_pkg__03a__03acpu8_program() = default;
    void init(Vtb_lab8__Syms* __restrict vlSymsp);
    virtual std::string to_string() const;
    std::string to_string_middle() const;
    ~Vtb_lab8_cpu8_pkg__03a__03acpu8_program() {}
};


#endif  // guard
