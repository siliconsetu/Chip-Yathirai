// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table implementation internals

#include "Vtb_lab8__pch.h"

Vtb_lab8__Syms::Vtb_lab8__Syms(VerilatedContext* contextp, const char* namep, Vtb_lab8* modelp)
    : VerilatedSyms{contextp}
    // Setup internal state of the Syms class
    , __Vm_modelp{modelp}
    // Setup top module instance
    , TOP{this, namep}
{
    // Check resources
    Verilated::stackCheck(2230);
    // Setup sub module instances
    TOP__cpu8_pkg.ctor(this, "cpu8_pkg");
    TOP__tb_lab8.ctor(this, "tb_lab8");
    TOP__cpu8_pkg__03a__03acpu8_iss__Vclpkg.ctor(this, "cpu8_pkg::cpu8_iss__Vclpkg");
    TOP__cpu8_pkg__03a__03acpu8_program__Vclpkg.ctor(this, "cpu8_pkg::cpu8_program__Vclpkg");
    TOP__tb_lab8__03a__03aasm__Vclpkg.ctor(this, "tb_lab8::asm__Vclpkg");
    // Configure time unit / time precision
    _vm_contextp__->timeunit(-12);
    _vm_contextp__->timeprecision(-12);
    // Setup each module's pointers to their submodules
    TOP.__PVT__cpu8_pkg = &TOP__cpu8_pkg;
    TOP.__PVT__tb_lab8 = &TOP__tb_lab8;
    TOP.cpu8_pkg__03a__03acpu8_iss__Vclpkg = &TOP__cpu8_pkg__03a__03acpu8_iss__Vclpkg;
    TOP.cpu8_pkg__03a__03acpu8_program__Vclpkg = &TOP__cpu8_pkg__03a__03acpu8_program__Vclpkg;
    TOP.tb_lab8__03a__03aasm__Vclpkg = &TOP__tb_lab8__03a__03aasm__Vclpkg;
    // Setup each module's pointer back to symbol table (for public functions)
    TOP.__Vconfigure(true);
    TOP__cpu8_pkg.__Vconfigure(true);
    TOP__tb_lab8.__Vconfigure(true);
    TOP__cpu8_pkg__03a__03acpu8_iss__Vclpkg.__Vconfigure(true);
    TOP__cpu8_pkg__03a__03acpu8_program__Vclpkg.__Vconfigure(true);
    TOP__tb_lab8__03a__03aasm__Vclpkg.__Vconfigure(true);
    // Setup scopes
}

Vtb_lab8__Syms::~Vtb_lab8__Syms() {
    // Tear down scopes
    // Tear down sub module instances
    TOP__tb_lab8__03a__03aasm__Vclpkg.dtor();
    TOP__cpu8_pkg__03a__03acpu8_program__Vclpkg.dtor();
    TOP__cpu8_pkg__03a__03acpu8_iss__Vclpkg.dtor();
    TOP__tb_lab8.dtor();
    TOP__cpu8_pkg.dtor();
}
