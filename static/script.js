function option() {
  var option_value = document.getElementById("options").value;
  console.log(option_value);
  send(option_value);
}

function send(option_value) {
    console.log("data received ", option_value);
    $.ajax(
        {
            // keys = type,url,contenType,data
            type: "POST",
            url: "/index",
            // url:"{{ url_for('NIFTY') }}",
            contenType: "application/json",
            data: option_value,
        }
    ).done(
        function(data){
            var table_data = document.getElementById("table_data");
            table_data.innerHTML = data[0]
        }
    )
}