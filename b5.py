print('-- NHAP THONG TIN BENH NHAN --');
name_patient = input('Nhap ten benh nhan: ');
id_patient = input('Nhap ma benh nhan: ');
temp_patient = float(input('Nhap nhiet do cua benh nhan: '));
rate_heart = int(input('Nhap nhip tim cua benh nhan: '));
weight_patient = float(input('Nhap can nang cua benh nhan: '));

print('-- PHIEU KHAM BENH --');
print('Ho va ten benh nhan la: ', name_patient);
print('Ma benh nhan la: ', id_patient);
print('Nhiet do cua benh nhan la: ', str(temp_patient));
print('Nhip tim cua benh nhan la: ', str(rate_heart));
print('Can nang cua benh nhan la: ', str(weight_patient));
print('Kieu du lieu: ', type(rate_heart));