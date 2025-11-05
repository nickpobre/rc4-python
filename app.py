class RC4:
    """
    Implementação educacional do cifrador de fluxo RC4.
    NÃO USE EM PRODUÇÃO.
    """
    def __init__(self, key: bytes):
        """
        Inicializa o cifrador usando o Algoritmo de Agendamento de Chave (KSA).
        """
        if not isinstance(key, bytes):
            raise TypeError("A chave deve ser do tipo bytes.")
            
        # 1. Inicializa o state vector (S) de 0 a 255
        self.S = list(range(256))
        
        j = 0
        key_len = len(key)
        
        # 2. Permuta o S com base na chave
        for i in range(256):
            j = (j + self.S[i] + key[i % key_len]) % 256
            # Troca S[i] e S[j]
            self.S[i], self.S[j] = self.S[j], self.S[i]
            
        # Inicializa os índices i e j para o PRGA
        self.i = 0
        self.j = 0

    def _keystream_byte(self):
        """
        Gera o próximo byte do fluxo pseudo-aleatório (PRGA).
        """
        self.i = (self.i + 1) % 256
        self.j = (self.j + self.S[self.i]) % 256
        
        # Troca S[i] e S[j]
        self.S[self.i], self.S[self.j] = self.S[self.j], self.S[self.i]
        
        # Gera o byte do fluxo (k)
        t = (self.S[self.i] + self.S[self.j]) % 256
        k = self.S[t]
        return k

    def crypt(self, data: bytes) -> bytes:
        """
        Criptografa ou descriptografa os dados de entrada (data)
        fazendo um XOR com o fluxo de bytes gerado.
        """
        if not isinstance(data, bytes):
            raise TypeError("Os dados devem ser do tipo bytes.")
            
        result = bytearray()
        
        for byte in data:
            # Gera o próximo byte do fluxo e faz o XOR com o byte dos dados
            keystream_k = self._keystream_byte()
            result.append(byte ^ keystream_k)
            
        return bytes(result)

# --- Exemplo de Uso ---

# 1. Defina uma chave (em bytes)
# Lembre-se, em um cifrador de fluxo, a mesma chave é usada para criptografar e descriptografar.
key = b'minha-chave-secreta'

# 2. Texto original (em bytes)
plaintext = b'Este e um texto de teste para o RC4.'

print(f"Original:   {plaintext.decode('utf-8')}")
print("-" * 40)

# 3. Criptografar
# Criamos uma instância do RC4 para a criptografia
cipher_encrypt = RC4(key)
encrypted_data = cipher_encrypt.crypt(plaintext)

print(f"Criptografado (bytes): {encrypted_data}")
print("-" * 40)

# 4. Descriptografar
# IMPORTANTE: Devemos criar uma NOVA instância do RC4 com a MESMA chave.
# Isso "reseta" o estado interno (S, i, j) para o início.
# Se reutilizássemos a instância 'cipher_encrypt', ela continuaria de onde parou.
cipher_decrypt = RC4(key)
decrypted_data = cipher_decrypt.crypt(encrypted_data)

print(f"Descriptografado: {decrypted_data.decode('utf-8')}")

# Verificação
assert plaintext == decrypted_data
print("\nVerificação: Sucesso! O texto original e o descriptografado são idênticos.")