class paquete:

    def __init__(self,peso,largo,ancho,alto):
        self.peso=peso
        self.largo=largo
        self.ancho=ancho
        self.alto=alto

    
    def peso_volumetrico(self):
        return(self.largo*self.ancho*self.alto)/5000
    
    def peso_facturable(self):
        volumetrico=self.peso_volumetrico()
        if self.peso>volumetrico:
            return self.peso
        else:
            return volumetrico


class envio:
    def __init__(self,paquete,servicio,destino):
        self.paquete=paquete
        self.servicio=servicio
        self.destino=destino

    def costos_base(self):
        if self.servicio== "estandar":
            return 500
        if self.servicio=="express":
            return 1200
        if self.servicio=="mismo_dia":
            return 2500
        if self.servicio== "retiro_en_sucursal":
            return 350
        return 0
        
    def recargo_xpeso(self): # el recargo depende del peso facturable del paquete
        peso=self.paquete.peso_facturable()
        if peso<=1:
            return 0
        if peso <=5:
            return (peso-1)*200 # $200 por cada kg adicional por encima de 1 kg
        
        return 800+(peso-5)* 350  # mas de 5 kg: $800 fijos + $350 por cada kg extra
    
    def obtener_multiplicador(self):
        # factores que dependen del destino geografico 
        if self.destino == "caba": 
            return 1.0
        if self.destino == "gba": 
            return 1.3
        if self.destino == "interior": 
            return 1.8
        if self.destino == "patagonia": 
            return 2.2
        return 1.0
    
    def calcular_costo_total(self):
        # se sigue el orden: (costo base + recargo) * factor de destino 
        base = self.costos_base()
        recargo = self.recargo_xpeso()
        subtotal = base + recargo
        factor = self.obtener_multiplicador()
        return subtotal * factor
    
