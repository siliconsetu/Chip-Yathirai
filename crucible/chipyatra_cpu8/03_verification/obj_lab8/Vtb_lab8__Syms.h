// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table internal header
//
// Internal details; most calling programs do not need this header,
// unless using verilator public meta comments.

#ifndef VERILATED_VTB_LAB8__SYMS_H_
#define VERILATED_VTB_LAB8__SYMS_H_  // guard

#include "verilated.h"

// INCLUDE MODEL CLASS

#include "Vtb_lab8.h"

// INCLUDE MODULE CLASSES
#include "Vtb_lab8___024root.h"
#include "Vtb_lab8_tb_lab8.h"
#include "Vtb_lab8_cpu8_pkg.h"
#include "Vtb_lab8_tb_lab8__03a__03aasm__Vclpkg.h"
#include "Vtb_lab8_cpu8_pkg__03a__03acpu8_iss__Vclpkg.h"
#include "Vtb_lab8_cpu8_pkg__03a__03acpu8_program__Vclpkg.h"

// SYMS CLASS (contains all model state)
class alignas(VL_CACHE_LINE_BYTES) Vtb_lab8__Syms final : public VerilatedSyms {
  public:
    // INTERNAL STATE
    Vtb_lab8* const __Vm_modelp;
    VlDeleter __Vm_deleter;
    bool __Vm_didInit = false;

    // MODULE INSTANCE STATE
    Vtb_lab8___024root             TOP;
    Vtb_lab8_cpu8_pkg              TOP__cpu8_pkg;
    Vtb_lab8_tb_lab8               TOP__tb_lab8;
    Vtb_lab8_cpu8_pkg__03a__03acpu8_iss__Vclpkg TOP__cpu8_pkg__03a__03acpu8_iss__Vclpkg;
    Vtb_lab8_cpu8_pkg__03a__03acpu8_program__Vclpkg TOP__cpu8_pkg__03a__03acpu8_program__Vclpkg;
    Vtb_lab8_tb_lab8__03a__03aasm__Vclpkg TOP__tb_lab8__03a__03aasm__Vclpkg;

    // CONSTRUCTORS
    Vtb_lab8__Syms(VerilatedContext* contextp, const char* namep, Vtb_lab8* modelp);
    ~Vtb_lab8__Syms();

    // METHODS
    const char* name() const { return TOP.vlNamep; }
};

#endif  // guard
