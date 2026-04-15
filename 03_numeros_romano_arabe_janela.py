# -*- coding: utf-8 -*-

###########################################################################
## Python code generated with wxFormBuilder (version 4.2.1-0-g80c4cb6)
## http://www.wxformbuilder.org/
##
## PLEASE DO *NOT* EDIT THIS FILE!
###########################################################################

import wx
import wx.xrc

import gettext
_ = gettext.gettext

###########################################################################
## Class fr_convert
###########################################################################

class fr_convert ( wx.Frame ):

    def __init__( self, parent ):
        wx.Frame.__init__ ( self, parent, id = wx.ID_ANY, title = _(u"Conversor romano arábico"), pos = wx.DefaultPosition, size = wx.Size( 403,244 ), style = wx.DEFAULT_FRAME_STYLE|wx.TAB_TRAVERSAL )

        self.SetSizeHints( wx.DefaultSize, wx.DefaultSize )

        bs_convert = wx.BoxSizer( wx.VERTICAL )

        self.st_informe = wx.StaticText( self, wx.ID_ANY, _(u"Digite um número romano ou arábico:"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.st_informe.Wrap( -1 )

        self.st_informe.SetFont( wx.Font( 15, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL, False, wx.EmptyString ) )

        bs_convert.Add( self.st_informe, 0, wx.ALIGN_CENTER_HORIZONTAL|wx.ALL, 10 )

        self.ta_digito = wx.TextCtrl( self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, 0 )
        self.ta_digito.SetMaxLength( 7 )
        self.ta_digito.SetFont( wx.Font( 15, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL, False, wx.EmptyString ) )

        bs_convert.Add( self.ta_digito, 0, wx.ALIGN_CENTER_HORIZONTAL|wx.ALL, 10 )

        self.st_result = wx.StaticText( self, wx.ID_ANY, _(u"_____"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.st_result.Wrap( -1 )

        self.st_result.SetFont( wx.Font( 15, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL, False, wx.EmptyString ) )

        bs_convert.Add( self.st_result, 0, wx.ALIGN_CENTER_HORIZONTAL|wx.ALL, 10 )

        self.bt_ok = wx.Button( self, wx.ID_ANY, _(u"Converter"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.bt_ok.SetFont( wx.Font( 15, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL, False, wx.EmptyString ) )

        bs_convert.Add( self.bt_ok, 0, wx.ALIGN_CENTER_HORIZONTAL|wx.ALL, 10 )


        self.SetSizer( bs_convert )
        self.Layout()

        self.Centre( wx.BOTH )

        # Connect Events
        self.bt_ok.Bind( wx.EVT_BUTTON, self.ebt_convert )

    def __del__( self ):
        pass


    # Virtual event handlers, override them in your derived class
    def ebt_convert( self, event ):
        v_numero_digitado = self.ta_digito.GetValue().strip()
        if not v_numero_digitado:
            self.st_result.SetLabel(_("Erro: Você não digitou nada."))
            return

        if v_numero_digitado.isdigit():
            self.fct_cnvt_to_roman(v_numero_digitado)
        elif all(c in 'IVXLCDMivxlcdm' for c in v_numero_digitado):
            self.fct_cnvt_to_arabic(v_numero_digitado)
        else:
            self.st_result.SetLabel(_("Erro: Entrada inválida. Digite um número arábico (ex: 12) ou romano (ex: XII)."))

    def fct_cnvt_to_roman(self, a_numero_arabico):
        """Converter número arábico para romano"""
        numero = int(a_numero_arabico)

        valores = [
            (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
            (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
            (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
        ]

        resultado = ''
        for valor, simbolo in valores:
            while numero >= valor:
                resultado += simbolo
                numero -= valor

        self.st_result.SetLabel(f"{a_numero_arabico} em romano é: {resultado}")


    def fct_cnvt_to_arabic(self, a_numero_romano):
        """Converter número romano para arábico"""
        valores = {
            'I': 1, 'V': 5, 'X': 10, 'L': 50,
            'C': 100, 'D': 500, 'M': 1000
        }

        numero = 0
        romano = a_numero_romano.upper()

        for i in range(len(romano)):
            if i + 1 < len(romano) and valores[romano[i]] < valores[romano[i + 1]]:
                numero -= valores[romano[i]]
            else:
                numero += valores[romano[i]]

        self.st_result.SetLabel(f"{a_numero_romano} em arábico é: {numero}")


if __name__ == "__main__":
    app = wx.App()
    frame = fr_convert(None)
    frame.Show()
    app.MainLoop()