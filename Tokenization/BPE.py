# BPE-byte pair encoding
from transformers import GPT2Tokenizer  # , BertTokenizer
# GPT2 model class used for BPE

text = "NLP preprocessing transformers unstructured textual data effectively"

gpt2_tok = GPT2Tokenizer.from_pretrained(
    "gpt2"
)  # model object-method takes the pretrained gpt2 model to do BPE
gpt2_tokens = gpt2_tok.tokenize(text)
print("\n GPT-2 Tokens:", gpt2_tokens)
print("GPT ids:", gpt2_tok.encode(text))
print("vocab sizes of gpt2:", gpt2_tok.vocab_size)


# word piece

# bert_tok=BertTokenizer.from_pretrained("bert-base-uncased")
# bert_token=bert_tok.tokenize(text)
# print('Bert_tokens:',bert_token)
# print("Bert ids:",bert_tok.encode(text))
# print("Bert vocab size:",bert_tok.vocab_size)


"""
OUTPUT:
 GPT-2 Tokens: ['N', 'LP', 'Ġpre', 'processing', 'Ġtransform', 'ers', 'Ġun', 'struct', 'ured', 'Ġtextual', 'Ġdata', 'Ġeffectively']
GPT ids: [45, 19930, 662, 36948, 6121, 364, 555, 7249, 1522, 40577, 1366, 6840]
vocab sizes of gpt2: 50257
"""
