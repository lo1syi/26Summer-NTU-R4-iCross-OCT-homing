import argparse
import time
from simplexMotor import SimplexMotor

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', default='COM3')
    parser.add_argument('--slave', type=int, default=1)
    args = parser.parse_args()

    motor = SimplexMotor(port=args.port, baudrate=57600, slave_id=args.slave, parity='E', stopbits=1, timeout=1.0, debug=False)

    try:
        motor.connect()
        print("Connected to motor successfully!")
        print("Press Ctrl+C to stop testing.")
        print("----------------------------------------")

        while True:
            result = motor.client.read_holding_registers(address=40, count=1, slave=motor.slave_id)
            if not result.isError():
                val = result.registers[0]
                print(f"       ",end='\r')
            else:
                print("Error: Read failed",end='\r')
            time.sleep(0.1)
         
    except KeyboardInterrupt:
        print("Stopped by user")
    finally:
        motor.close()

if __name__ == '__main__':
    main()
