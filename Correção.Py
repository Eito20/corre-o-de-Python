from hub import port
import motor_pair
import motor
import color
import color_sensor

async def main():
    while True:
        if color_sensor.color(port.A) is color.RED:
            # parte inicial da volta
           motor_pair.pair(motor_pair.PAIR_1, port.D, port.C, 150)
        
            await motor.run_for_degrees(port.D, -180, 200)
            await motor.run_for_degrees(port.C, 180, 200)
            await motor.run_for_degrees(port.D, -230, 200)
            await motor.run_for_degrees(port.C, 180, 200)

            await motor.run_for_degrees(port.D, -180, 200)
            await motor.run_for_degrees(port.C, 180, 200)
            await motor.run_for_degrees(port.D, -230, 200)
            await motor.run_for_degrees(port.C, 180, 200)

            await motor.run_for_degrees(port.D, -180, 200)
            await motor.run_for_degrees(port.C, 180, 200)
            await motor.run_for_degrees(port.D, -230, 200)
            await motor.run_for_degrees(port.C, 180, 200)

            motor_pair.pair(motor_pair.PAIR_1, port.D, port.C)

            await motor_pair.pair(motor_pair.PAIR_1, port.D, port.C, 150)

            await motor_pair.pair(motor_pair.PAIR_1, port.D, port.C, 180, 150)
            await motor_pair.pair(motor_pair.PAIR_1, port.D, port.C, -180, 150)

            await motor.run_for_degrees(port.B, -360, 150)
            await motor.run_for_degrees(port.B, 360, 150)

            await motor_pair.pair(motor_pair.PAIR_1, port.C, port.D, 90, 0, 150)




            #Importar os motores D e C e andar para frente e para trás
            motor_pair.pair(motor_pair.PAIR_1, port.D, port.C)

            await motor_pair.move_for_degrees(motor_pair.PAIR_1, -130, 0, velocity=110)

            await motor_pair.move_for_degrees(motor_pair.PAIR_1, -180, 0, velocity=110)

            await motor.run_for_degrees(port.C, 180, 110)
            await motor.run_for_degrees(port.D, 90, 110)

            await motor.run_for_degrees(port.B, 360, 110)

            await motor.run_for_degrees(port.D, -200, 110)

            await motor.run_for_degrees(port.C, -90, 100)
            await motor.run_for_degrees(port.D, -100, 100)
            await motor.run_for_degrees(port.C, 90, 100)
            await motor.run_for_degrees(port.D, 100, 100)

            await motor.run_for_degrees(port.B, 720, 150)
