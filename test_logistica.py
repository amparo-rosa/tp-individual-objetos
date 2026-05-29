import unittest
from tpindividual import paquete, envio

class testPDPEnvios(unittest.TestCase):

    def test_peso_volumetrico(self):
        #una caja de 50x50x50 debe dar 25kg
        p=paquete(1,50,50,50)
        self.assertEqual (p.peso_volumetrico(),25.0)

    def test_peso_facturable(self):
        #caso 1: 0,5 kg ->(20x15x5)/5000
        p=paquete(0.5,20,15,5)
        self.assertEqual (p.peso_facturable(),0.5)

    def test_peso_facturable_real(self):
        #caso 2: 0,3 kg -> (50x50x50)/5000
        p=paquete(3,50,50,50)
        self.assertEqual (p.peso_facturable(),25.0) #peso real 3kg y volumetrico 25kg por tamaño

    def test_costo_base_retiro(self):
        #retiro en sucursal
        p=paquete(1,10,10,10)
        e=envio(p,"retiro_en_sucursal","caba")
        self.assertEqual (e.costos_base(),350)

    def test_recargo(self):
        #para 3kg (3-1)*200= $400
        p=paquete(3,10,10,10)
        e=envio(p,"estandar","caba")
        self.assertEqual (e.recargo_xpeso(),400)

    def test_recargo_mayor5kg(self):
        #paquete 25kg -> $800+(peso-5)*350 -> $800+(20*350)=$7800
        p=paquete(25,1,1,1)
        e=envio(p,"estandar","caba")
        self.assertEqual (e.recargo_xpeso(),7800)

    def test_multiplicador(self):
        p=paquete(1,1,1,1)
        e=envio(p,"estandar","patagonia")
        self.assertEqual (e.obtener_multiplicador(),2.2)

#test completo

    def test_calculo_caso1(self):
        #libro liviano ->$500 base +$0 recargo *1.0 factor =$500
        p=paquete(0.5,20,15,5)
        e=envio(p,"estandar","caba")
        self.assertEqual (e.calcular_costo_total(),500)

    def test_calculo_caso2(self):
        #voluminoso ->$1200+$7800*1.8= $16.200
        p=paquete(3,50,50,50)
        e=envio(p,"express","interior")
        self.assertEqual (e.calcular_costo_total(),16200)


if __name__ == "__main__":
    unittest.main()


