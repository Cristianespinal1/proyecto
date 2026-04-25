from flask import Flask , jsonify,render_template
from flask_mysqldb import MySQL
app =Flask(__name__)
mysql =MySQL(app)
#conescxion a la bd tienda en mysql
app.config['MYSQL_HOST']="localhost"
app.config['MYSQL_USER']="root"
app.config['MYSQL_PASSWORD']=""
app.config['MYSQL_DB']="tienda3_db"
@app.route('/')
def inicio():
    return render_template ("index.html")
@app.route('/testdb')
def test():
        cursor = mysql.connection.cursor()
        sql = "SELECT 1"
        cursor.execute(sql)
        return "¡Conexión exitosa!"

@app.route('/categorias',methods=['GET'])
def listar_categorias():
        cursor = mysql.connection.cursor()
        sql = "SELECT id , nombre from categoria"
        cursor.execute(sql)
        datos=cursor.fetchall()
        if datos is None:
            msg = {
            "mensage": "No existe producto!!"
             }
            return jsonify(msg)
        categorias=[]
        for fila in datos:
            categorias.append(
                {
                    "id":fila[0],
                    "nombre":fila[1]
                }
            )
        cursor.close()
        return jsonify(categorias)
    
@app.route('/categorias/<int:id>', methods=['GET'])
def categoria_id(id):
    cursor = mysql.connection.cursor()
    sql = """SELECT id, nombre FROM categoria
             WHERE id = %s"""
    cursor.execute(sql,(id,))
    datos = cursor.fetchone()

    if datos is None:
        msg = {
            "mensage": "No existe producto!!"
        }
        return jsonify(msg)
   
    categorias = []
    categorias.append(
        {
            "id": datos[0],
            "nombre": datos[1],
        }
    )
    cursor.close()
    return jsonify(categorias) 
    
@app.route('/productos/<int:id>', methods=['GET'])
def producto_id(id):
    cursor = mysql.connection.cursor()
    sql = """SELECT id, nombre, precio, stock, categoria_id
             FROM producto
             WHERE id = %s"""
    cursor.execute(sql,(id,))
    datos = cursor.fetchone()

    if datos is None:
        msg = {
            "mensage": "No existe producto!!"
        }
        return jsonify(msg)
   
    productos = []
    productos.append(
        {
            "id": datos[0],
            "nombre": datos[1],
            "precio": float(datos[2]),
            "stock": datos[3],
            "categoria_id": datos[4]
        }
    )
    cursor.close()
    return jsonify(productos) 

@app.route('/productos',methods=['GET'])
def listar_productos():
        cursor = mysql.connection.cursor()
        sql = "SELECT id , nombre, precio, stock, categoria_id from producto"
        cursor.execute(sql)
        datos=cursor.fetchall()
        if datos is None:
            msg = {
            "mensage": "No existe producto!!"
             }
            return jsonify(msg)
        productos=[]
        for fila in datos:
            productos.append(
                {
                    "id":fila[0],
                    "nombre":fila[1],
                    "precio":fila[2],
                    "stock": fila[3],
                    "cotegoria_id":fila[4]
                }
            )
        cursor.close()
        return jsonify(productos)
@app.route('/productos_categoria',methods=['GEt'])
def productos_con_categoria():
    cursor = mysql.connection.cursor()
    sql = """SELECT p.id, p.nombre, p.stock,p.precio, c.nombre  FROM producto p 
             join categoria c on p.categoria_id=c.id  """
    cursor.execute(sql)
    datos=cursor.fetchall()
    
    productos=[]
    for fila in datos:
        productos.append(
            {
                "id":fila[0],
                "nombre":fila[1],
                "precio":fila[2],
                "stock": fila[3],
                "cotegoria":fila[4] 
            }
        )
    cursor.close()
    return jsonify(productos)


@app.route('/productos/categoria/<int:id>',methods=['GET'])
def  productos_por_categoria(id):
    cursor = mysql.connection.cursor()
    sql = """SELECT p.id, p.nombre, p.stock,p.precio, c.nombre  FROM producto p 
             join categoria c on p.categoria_id=c.id WHERE c.id= %s; """
    cursor.execute(sql,(id,))
    datos=cursor.fetchall()
    productos=[]
    for fila in datos:
        productos.append(
            {
                "id":fila[0],
                "nombre":fila[1],
                "precio":float(fila[2]),
                "stock": fila[3],
                "cotegoria":fila[4] 
            }
        )
    cursor.close()
    return jsonify(productos)
    
@app.route('/productos/mas_caro', methods=['GET'])
def producto_mas_caro():
    cursor = mysql.connection.cursor()
    sql=""" SELECT id, nombre, precio, stock,  categoria_id
             FROM producto ORDER by precio DESC LIMIT 1"""
    cursor.execute(sql)
    datos = cursor.fetchone()
    producto=[]
    producto.append(
        {
            "id": datos[0],
            "nombre": datos[1],
            "precio": float(datos[2]),
            "stock": datos[3],
            "categoria_id": datos[4]
        }
    )
    cursor.close()
    return jsonify(producto)


@app.route('/productos/poco_stock', methods=['GET'])
def prodcutos_con_poco():
    cursor = mysql.connection.cursor()
    sql=""" SELECT id, nombre,  precio, stock, categoria_id 
            FROM producto ORDER by stock ASC LIMIT 1"""
    cursor.execute(sql)
    datos = cursor.fetchone()
    producto=[]
    producto.append(
        {
            "id": datos[0],
            "nombre": datos[1],
            "precio": float(datos[2]),
            "stock": datos[3],
            "categoria_id": datos[4]
        }
    )
    cursor.close()
    return jsonify(producto)


@app.route('/productos_catidad/categoria',methods=['GET'])
def productosporcategoria():
    cursor = mysql.connection.cursor()
    sql = """SELECT c.id, c.nombre, COUNT(p.id) FROM categoria c 
           LEFT JOIN producto p ON c.id = p.categoria_id GROUP BY c.nombre; """
    cursor.execute(sql)
    datos=cursor.fetchall()
    productos=[]
    for fila in datos:
        productos.append(
            {
                "id":fila[0],
               "nombre":fila[1],
               "total_productos":fila[2]
            }
        )
    cursor.close()
    return jsonify(productos)
    
     
       

if __name__=="__main__":
    app.run(debug=True)