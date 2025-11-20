#!/usr/bin/env sage

# Curve parameters
p = 0xaaaaf87fbd3193bd8694744850f87f56e8bb81d15f8f7c959f5bd2a13096ae985865d1a0fe89d323739bb133e9f1d6b405a1f1d9e9fad2cac689d632eb6e2da5
a = 0x54bd54fde6e65ea08b427d45d84879777486998a319d8fdd3165456599fe3919fa9e7f7d15b05cfa8e5ce5f36f913d969f38c9bd919121d4d4efdd381666bdc3
b = 0x787b07e684fdf15356f827cda7d5368b63d8979cdd03936453a173bb9ba0dbc6485967f555a4d64752a9ca767dc5b026d41a6cf0d5a76e165b9555031ee95b93

Gx = 0x8cf53c9ea47a14932e59267cf90b90602d97138dd863b06209460a9027e97abe36c47311cf52e271ce475a9c1be8061580771325c6148292b839c0ec63548183
Gy = 0x00f8da4b81c1e09ebf9d15c7d9935860fe47c15ed742b3541b068ff6ab82275c6c3911d409f6a86ee90c28567c6ea1c22f8aacb840b214347a98be5af93ad04a

Px = 1107751467283484581339685693042447484951438570957439301367560899071478926890605282933143699706780128413045745430918152055793870400912291841033606799372355
Py = 2319470716361976168100931123036066290401911332292980251950539855023309192479639628551218154375069590318835086076000362891194196288857696051424940940036085

Qx = 148861624467420572756372051442999844041329902499076393389036083209443194497117835149907516248339444218459216607176352405659238300975428902837282721270903
Qy = 8546741460714022721067855859962813672611408553236955812717837849238042505746103081213503744490168389346045452391601727738608422309300128151064531079038012

print("="*70)
print("ECC Challenge - Optimized with Pollard's Kangaroo")
print("="*70)

F = GF(p)
E = EllipticCurve(F, [a, b])

G = E(Gx, Gy)
P = E(Px, Py)
Q = E(Qx, Qy)

print("\nSolving Q = m * P with bounds [2^200, 2^400]")
print("(Flag is ASCII text, estimated 25-50 bytes)\n")

# Use Pollard's kangaroo with bounded search
# Flag is ~30-40 chars = 240-320 bits
lower_bound = 2^200
upper_bound = 2^400

print(f"Lower bound: 2^200")
print(f"Upper bound: 2^400")
print("Starting Pollard's Kangaroo...\n")

try:
    m = Q.discrete_log(P, bounds=(lower_bound, upper_bound))
    print(f"\n🚩 SUCCESS! Found m = {m}\n")
    
    # Convert to string
    byte_len = (m.bit_length() + 7) // 8
    flag_bytes = m.to_bytes(byte_len, byteorder='big')
    flag = flag_bytes.decode('utf-8', errors='ignore')
    
    print(f"FLAG: {flag}")
    
except Exception as e:
    print(f"Bounded search failed: {e}")
    print("\nTrying unbounded discrete log (may take longer)...")
    try:
        m = Q.discrete_log(P)
        print(f"\n🚩 Found m = {m}")
        byte_len = (m.bit_length() + 7) // 8
        flag_bytes = m.to_bytes(byte_len, byteorder='big')
        flag = flag_bytes.decode('utf-8', errors='ignore')
        print(f"FLAG: {flag}")
    except Exception as e2:
        print(f"Failed: {e2}")
