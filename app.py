    os_list = []
    for os in ordens:
        os_list.append({
            'id': os['id'],
            'data': os['data'],
            'solicitante': os['solicitante'],
            'departamento': os['departamento'],
            'equipamento': os['equipamento'],
            'problema': os['problema'],
            'tipo': os['tipo'],
            'status': os['status'],
            'data_conclusao': os['data_conclusao'],
            'solucao': os['solucao'],
            'tecnico_nome': os['tecnico_nome'],
            'tecnico_whatsapp': os['tecnico_whatsapp']
        })
    return jsonify(os_list)
# =================================================================
# 5. INICIALIZAÇÃO DO PROGRAMA
# =================================================================
if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0')