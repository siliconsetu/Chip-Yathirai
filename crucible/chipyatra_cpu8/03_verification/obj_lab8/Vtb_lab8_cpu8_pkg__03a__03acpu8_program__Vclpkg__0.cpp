// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_lab8.h for the primary calling header

#include "Vtb_lab8__pch.h"

void Vtb_lab8_cpu8_pkg__03a__03acpu8_program::__VnoInFunc_post_randomize(Vtb_lab8__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+          Vtb_lab8_cpu8_pkg__03a__03acpu8_program::__VnoInFunc_post_randomize\n"); );
    // Locals
    CData/*7:0*/ __Vfunc_op_len__0__op;
    __Vfunc_op_len__0__op = 0;
    CData/*7:0*/ __Vfunc_op_len__1__op;
    __Vfunc_op_len__1__op = 0;
    CData/*7:0*/ __Vfunc_op_len__2__op;
    __Vfunc_op_len__2__op = 0;
    // Body
    IData/*31:0*/ __VlefCall_5__op_len;
    CData/*7:0*/ __VlefCond_4;
    CData/*7:0*/ __VlefExpr_3;
    IData/*31:0*/ __VlefExpr_2;
    IData/*31:0*/ __VlefCall_1__op_len;
    IData/*31:0*/ __VlefCall_0__op_len;
    IData/*31:0*/ unnamedblk1__DOT__i;
    unnamedblk1__DOT__i = 0;
    IData/*31:0*/ unnamedblk2__DOT__i;
    unnamedblk2__DOT__i = 0;
    IData/*31:0*/ unnamedblk3__DOT__i;
    unnamedblk3__DOT__i = 0;
    IData/*31:0*/ unnamedblk4__DOT__i;
    VlQueue<IData/*31:0*/> addr;
    IData/*31:0*/ pc;
    addr.clear();
    addr.atDefault() = 0;
    pc = 0U;
    unnamedblk1__DOT__i = 0U;
    while (VL_GTES_III(32, 0x000000ffU, unnamedblk1__DOT__i)) {
        this->__PVT__image[(0x000000ffU & unnamedblk1__DOT__i)] = 0U;
        unnamedblk1__DOT__i = ((IData)(1U) + unnamedblk1__DOT__i);
    }
    unnamedblk2__DOT__i = 0U;
    while (VL_LTS_III(32, unnamedblk2__DOT__i, this->__PVT__ops.size())) {
        addr.push_back(pc);
        __Vfunc_op_len__0__op = this->__PVT__ops.at(unnamedblk2__DOT__i);
        __VlefCall_0__op_len = 0U;
        __VlefCall_0__op_len = ((((5U == (IData)(__Vfunc_op_len__0__op)) 
                                  | (6U == (IData)(__Vfunc_op_len__0__op))) 
                                 | (9U == (IData)(__Vfunc_op_len__0__op)))
                                 ? 1U : 2U);
        pc = (pc + __VlefCall_0__op_len);
        unnamedblk2__DOT__i = ((IData)(1U) + unnamedblk2__DOT__i);
    }
    addr.push_back(pc);
    pc = 0U;
    unnamedblk3__DOT__i = 0U;
    while (VL_LTS_III(32, unnamedblk3__DOT__i, this->__PVT__ops.size())) {
        this->__PVT__image[(0x000000ffU & pc)] = this->__PVT__ops.at(unnamedblk3__DOT__i);
        __Vfunc_op_len__1__op = this->__PVT__ops.at(unnamedblk3__DOT__i);
        __VlefCall_1__op_len = 0U;
        __VlefCall_1__op_len = ((((5U == (IData)(__Vfunc_op_len__1__op)) 
                                  | (6U == (IData)(__Vfunc_op_len__1__op))) 
                                 | (9U == (IData)(__Vfunc_op_len__1__op)))
                                 ? 1U : 2U);
        if ((2U == __VlefCall_1__op_len)) {
            if ((7U == this->__PVT__ops.at(unnamedblk3__DOT__i))) {
                __VlefExpr_2 = VL_URANDOM_RANGE_I(this->__PVT__n, 
                                                  ((IData)(1U) 
                                                   + unnamedblk3__DOT__i));
                __VlefExpr_3 = (0x000000ffU & addr.at(__VlefExpr_2));
                __VlefCond_4 = __VlefExpr_3;
            } else {
                __VlefCond_4 = this->__PVT__opnd.at(unnamedblk3__DOT__i);
            }
            this->__PVT__image[(0x000000ffU & ((IData)(1U) 
                                               + pc))] 
                = __VlefCond_4;
        }
        __Vfunc_op_len__2__op = this->__PVT__ops.at(unnamedblk3__DOT__i);
        __VlefCall_5__op_len = 0U;
        __VlefCall_5__op_len = ((((5U == (IData)(__Vfunc_op_len__2__op)) 
                                  | (6U == (IData)(__Vfunc_op_len__2__op))) 
                                 | (9U == (IData)(__Vfunc_op_len__2__op)))
                                 ? 1U : 2U);
        pc = (pc + __VlefCall_5__op_len);
        unnamedblk3__DOT__i = ((IData)(1U) + unnamedblk3__DOT__i);
    }
    this->__PVT__image[(0x000000ffU & pc)] = 4U;
    this->__PVT__image[(0x000000ffU & ((IData)(1U) 
                                       + pc))] = 0xc8U;
    this->__PVT__image[(0x000000ffU & ((IData)(2U) 
                                       + pc))] = 8U;
    this->__PVT__image[(0x000000ffU & ((IData)(3U) 
                                       + pc))] = 0xc8U;
    this->__PVT__image[(0x000000ffU & ((IData)(4U) 
                                       + pc))] = 9U;
    unnamedblk4__DOT__i = 0U;
    while (VL_GTS_III(32, 0x00000080U, unnamedblk4__DOT__i)) {
        if ((0x000000c8U != ((IData)(0x00000080U) + unnamedblk4__DOT__i))) {
            this->__PVT__image[(0x000000ffU & ((IData)(0x80U) 
                                               + unnamedblk4__DOT__i))] 
                = this->__PVT__data[(0x0000007fU & unnamedblk4__DOT__i)];
        }
        unnamedblk4__DOT__i = ((IData)(1U) + unnamedblk4__DOT__i);
    }
}

void Vtb_lab8_cpu8_pkg__03a__03acpu8_program::init(Vtb_lab8__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+          Vtb_lab8_cpu8_pkg__03a__03acpu8_program::new\n"); );
    // Body
    _ctor_var_reset(vlSymsp);
}

void Vtb_lab8_cpu8_pkg__03a__03acpu8_program::__VnoInFunc_c_len_resize_constrained_array(Vtb_lab8__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+          Vtb_lab8_cpu8_pkg__03a__03acpu8_program::__VnoInFunc_c_len_resize_constrained_array\n"); );
    // Locals
    IData/*31:0*/ __Vops_size;
    __Vops_size = 0;
    IData/*31:0*/ __Vopnd_size;
    __Vopnd_size = 0;
    // Body
    this->__PVT__ops.resize(__Vops_size);
    this->__PVT__opnd.resize(__Vopnd_size);
}

void Vtb_lab8_cpu8_pkg__03a__03acpu8_program::_ctor_var_reset(Vtb_lab8__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+          Vtb_lab8_cpu8_pkg__03a__03acpu8_program::_ctor_var_reset\n"); );
    // Body
    (void)vlSymsp;  // Prevent unused variable warning
    __PVT__ops.atDefault() = 0;
    __PVT__opnd.atDefault() = 0;
    for (int __Vi0 = 0; __Vi0 < 128; ++__Vi0) {
        __PVT__data[__Vi0] = 0;
    }
    __PVT__n = 0;
    for (int __Vi0 = 0; __Vi0 < 256; ++__Vi0) {
        __PVT__image[__Vi0] = 0;
    }
}

std::string Vtb_lab8_cpu8_pkg__03a__03acpu8_program::to_string() const {
    VL_DEBUG_IF(VL_DBG_MSGF("+          Vtb_lab8_cpu8_pkg__03a__03acpu8_program::to_string\n"); );
    // Body
    return ("'{"s + to_string_middle() + "}");
}

std::string Vtb_lab8_cpu8_pkg__03a__03acpu8_program::to_string_middle() const {
    VL_DEBUG_IF(VL_DBG_MSGF("+          Vtb_lab8_cpu8_pkg__03a__03acpu8_program::to_string_middle\n"); );
    // Body
    std::string out;
    out += "ops:" + VL_TO_STRING(__PVT__ops);
    out += ", opnd:" + VL_TO_STRING(__PVT__opnd);
    out += ", data:" + VL_TO_STRING(__PVT__data);
    out += ", n:" + VL_TO_STRING(__PVT__n);
    out += ", image:" + VL_TO_STRING(__PVT__image);
    return (out);
}
