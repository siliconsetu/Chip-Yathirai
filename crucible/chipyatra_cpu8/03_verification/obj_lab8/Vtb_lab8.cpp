// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Model implementation (design independent parts)

#include "Vtb_lab8__pch.h"

//============================================================
// Constructors

Vtb_lab8::Vtb_lab8(VerilatedContext* _vcontextp__, const char* _vcname__)
    : VerilatedModel{*_vcontextp__}
    , vlSymsp{new Vtb_lab8__Syms(contextp(), _vcname__, this)}
    , __PVT__tb_lab8{vlSymsp->TOP.__PVT__tb_lab8}
    , __PVT__cpu8_pkg{vlSymsp->TOP.__PVT__cpu8_pkg}
    , tb_lab8__03a__03aasm__Vclpkg{vlSymsp->TOP.tb_lab8__03a__03aasm__Vclpkg}
    , cpu8_pkg__03a__03acpu8_iss__Vclpkg{vlSymsp->TOP.cpu8_pkg__03a__03acpu8_iss__Vclpkg}
    , cpu8_pkg__03a__03acpu8_program__Vclpkg{vlSymsp->TOP.cpu8_pkg__03a__03acpu8_program__Vclpkg}
    , rootp{&(vlSymsp->TOP)}
{
    // Register model with the context
    contextp()->addModel(this);
}

Vtb_lab8::Vtb_lab8(const char* _vcname__)
    : Vtb_lab8(Verilated::threadContextp(), _vcname__)
{
}

//============================================================
// Destructor

Vtb_lab8::~Vtb_lab8() {
    delete vlSymsp;
}

//============================================================
// Evaluation function

#ifdef VL_DEBUG
void Vtb_lab8___024root___eval_debug_assertions(Vtb_lab8___024root* vlSelf);
#endif  // VL_DEBUG
void Vtb_lab8___024root___eval_static(Vtb_lab8___024root* vlSelf);
void Vtb_lab8___024root___eval_initial(Vtb_lab8___024root* vlSelf);
void Vtb_lab8___024root___eval_settle(Vtb_lab8___024root* vlSelf);
void Vtb_lab8___024root___eval(Vtb_lab8___024root* vlSelf);

void Vtb_lab8::eval_step() {
    VL_DEBUG_IF(VL_DBG_MSGF("+++++TOP Evaluate Vtb_lab8::eval_step\n"); );
#ifdef VL_DEBUG
    // Debug assertions
    Vtb_lab8___024root___eval_debug_assertions(&(vlSymsp->TOP));
#endif  // VL_DEBUG
    vlSymsp->__Vm_deleter.deleteAll();
    if (VL_UNLIKELY(!vlSymsp->__Vm_didInit)) {
        VL_DEBUG_IF(VL_DBG_MSGF("+ Initial\n"););
        Vtb_lab8___024root___eval_static(&(vlSymsp->TOP));
        Vtb_lab8___024root___eval_initial(&(vlSymsp->TOP));
        Vtb_lab8___024root___eval_settle(&(vlSymsp->TOP));
        vlSymsp->__Vm_didInit = true;
    }
    VL_DEBUG_IF(VL_DBG_MSGF("+ Eval\n"););
    Vtb_lab8___024root___eval(&(vlSymsp->TOP));
    // Evaluate cleanup
    Verilated::endOfEval(vlSymsp->__Vm_evalMsgQp);
}

//============================================================
// Events and timing
bool Vtb_lab8::eventsPending() { return !vlSymsp->TOP.__VdlySched.empty() && !contextp()->gotFinish(); }

uint64_t Vtb_lab8::nextTimeSlot() { return vlSymsp->TOP.__VdlySched.nextTimeSlot(); }

//============================================================
// Utilities

const char* Vtb_lab8::name() const {
    return vlSymsp->name();
}

//============================================================
// Invoke final blocks

void Vtb_lab8___024root___eval_final(Vtb_lab8___024root* vlSelf);

VL_ATTR_COLD void Vtb_lab8::final() {
    contextp()->executingFinal(true);
    Vtb_lab8___024root___eval_final(&(vlSymsp->TOP));
    contextp()->executingFinal(false);
}

//============================================================
// Implementations of abstract methods from VerilatedModel

const char* Vtb_lab8::hierName() const { return vlSymsp->name(); }
const char* Vtb_lab8::modelName() const { return "Vtb_lab8"; }
unsigned Vtb_lab8::threads() const { return 1; }
void Vtb_lab8::prepareClone() const { contextp()->prepareClone(); }
void Vtb_lab8::atClone() const {
    contextp()->threadPoolpOnClone();
}
