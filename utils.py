#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri May 12 09:10:57 2023

@author: sean
"""
from ecdsa import SigningKey, NIST521p
from tinyec import registry, ec as ec
from Crypto.Cipher import AES
from Crypto.PublicKey import RSA
import secrets
import hashlib


curve = registry.get_curve('brainpoolP192r1')

def generateKeyPairs():
    global curve
    sk = SigningKey.generate(curve=NIST521p)
    vk = sk.verifying_key
    with open("tm_ecdsa.pem", "wb") as f:
        f.write(sk.to_pem())
    with open("tm_ecdsa_pub.pem", "wb") as f:
        f.write(vk.to_pem())

def checkValidEmail(emailString:str) -> str:
    emailString=emailString.strip()
    while " " in emailString:
        emailString.replace(" ", "")
    assert "@" in emailString, "Invalid email address. (Missing '@')"
    assert emailString.count("@") == 1, "Invalid email address. (Too many '@')"
    assert "." in emailString, "Invalid email address. (Missing '.')"
    return emailString

def encrypt_AES_GCM(msg, secretKey):
    aesCipher = AES.new(secretKey, AES.MODE_GCM)
    ciphertext, authTag = aesCipher.encrypt_and_digest(msg)
    return (ciphertext, aesCipher.nonce, authTag)

def decrypt_AES_GCM(ciphertext, nonce, authTag, secretKey):
    aesCipher = AES.new(secretKey, AES.MODE_GCM, nonce)
    plaintext = aesCipher.decrypt_and_verify(ciphertext, authTag)
    return plaintext

def ecc_point_to_256_bit_key(point: ec.Point):
    sha = hashlib.sha256(int.to_bytes(point.x, 32, 'big'))
    sha.update(int.to_bytes(point.y, 32, 'big'))
    return sha.digest()

def encrypt_ECC(msg, recipientPubKey, senderPrivKey):
    global curve
    sharedECCKey = senderPrivKey * recipientPubKey
    secretKey = ecc_point_to_256_bit_key(sharedECCKey)
    ciphertext, nonce, authTag = encrypt_AES_GCM(msg, secretKey)
    return (ciphertext, nonce, authTag)

def decrypt_ECC(encryptedMsg, recipientPrivKey, senderPubKey):
    (ciphertext, nonce, authTag) = encryptedMsg
    sharedECCKey = recipientPrivKey * senderPubKey
    secretKey = ecc_point_to_256_bit_key(sharedECCKey)
    plaintext = decrypt_AES_GCM(ciphertext, nonce, authTag, secretKey)
    return plaintext

def generateECCkeyObject() -> int:
    global curve
    return secrets.randbelow(curve.field.n)

def generateECCkeyFile(fileName: str = "companyPrivKey"):
    privKey = generateECCkeyObject()
    while not privKey & 1:
        privKey = generateECCkeyObject()
    pk = RSA.construct((privKey, 65537))
    stream = pk.publickey().export_key()
    with open(fileName+".pem", "wb") as fh:
        fh.write(stream)

def readRSAKeyFile(filePath: str) -> int:
    key = RSA.importKey(open(filePath).read())
    return key.n

def getPublicKeyFromPrivate(privKey: int) -> ec.Point:
    return privKey * curve.g

def getPublicKeyFromXYCoords(x: int, y: int) -> ec.Point:
    return ec.Point(curve, x, y)

if __name__ == "__main__":
    # Create a private key for the company
    buildCompanyKey = False
    if buildCompanyKey:
        generateECCkeyFile()
    
    buildGenericKey = True
    if buildGenericKey:
        generateECCkeyFile("vereinSigningKey")
        generateKeyPairs()
    # Test message encryption
    testMessaging = False
    if testMessaging:
        import os
        generateECCkeyFile("receiver")
        generateECCkeyFile("sender")
        rk = readRSAKeyFile("receiver.pem")
        sk = readRSAKeyFile("sender.pem")
        rk_pub = getPublicKeyFromPrivate(rk)
        sk_pub = getPublicKeyFromPrivate(sk)
        os.remove("receiver.pem")
        os.remove("sender.pem")
        senderMsg = b"Hey yo, I got sumthin' to say!"
        enc_msg = encrypt_ECC(senderMsg, rk_pub, sk)
        dec_msg = decrypt_ECC(enc_msg, rk, sk_pub)
        
        print(dec_msg)