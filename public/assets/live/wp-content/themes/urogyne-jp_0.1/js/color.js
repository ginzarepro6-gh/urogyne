(function($) {
$(function() {
  // すべての .js-items 要素に対して処理を実行
  /*$('.js-item').each(function() {	WUF-R22-2-bl-m
    var typeTrigger = $(this).find('.js-type-trigger');
    var typeColor = $(this).find('.js-type-color');

    typeTrigger.on('change', function() {
      // 選択された値を取得
      var selectedValue = typeTrigger.val();

      // .js-type-color の選択肢を制御
      if (selectedValue === '-c') {
        typeColor.val('');
        typeColor.prop('disabled', true); // 他の選択肢を無効にする
      } else {
        // ミディーまたはらくらくの場合は全て選べる
        typeColor.prop('disabled', false); // すべての選択肢を有効にする
      }
    });
  });*/
    $('.js-item form').each(function() {
        const productId = $(this).find('input[name="number1"]').val();
        const selectedNumber1 = $(this).find('select[name="number1"]');
        
        const productRules = {
            "WUF-R22": [
                "-1-c-*",
                "-2-c",
                "-4-c-*",
                "-3-c",
                "-2-m",
                "-2-m-bk",
                "-2-bl-p",
                "-2-bl-w",
            ],
            "WUF-S22": [
                "-1-m-bk",
                "-2-m-bk",
                "-2-m-bk",
            ]
        };

        if (productRules[productId]) {
            // ページ読み込み時に現在の値を取得して初期化処理
            applyRules(selectedNumber1, productRules[productId]);
            
            // selectが変更されたときの処理
            $(this).on('change', 'select[name="number1"]', function() {
                applyRules(selectedNumber1, productRules[productId]);
            });
        }
    });

    function applyRules(selectedNumber1, rules) {
        const selectedValues = selectedNumber1.map(function() {
            return $(this).val();
        }).get().join(''); 

        selectedNumber1.find('option').prop('disabled', false);

        for (const rule of rules) {
            if (isSimilar(rule, selectedValues)) {
                let differences = getDifferentElements(rule, selectedValues);
                if (differences[0]) {
                    if (differences[0].value !== '*') {
                        selectedNumber1.eq(differences[0].index).find('option[value="-'+differences[0].value+'"]').prop('disabled', true);
                    } else {
                        selectedNumber1.eq(differences[0].index).find('option[value^="-"]').prop('disabled', true);
                    }
                }
            }
        }
    }
});
})(jQuery);

function isSimilar(str1, str2) {
    const arr1 = str1.split('-');
    const arr2 = str2.split('-');

    if (Math.abs(arr1.length - arr2.length) > 1) {
        return false;
    }

    let diffCount = 0;

    for (let i = 0; i < Math.max(arr1.length, arr2.length); i++) {
        if (arr1[i] !== arr2[i]) {
            diffCount++;
        }
    }
  
    return diffCount === 1 || diffCount === 0;
}

function getDifferentElements(str1, str2) {
    const arr1 = str1.split('-').slice(1);
    const arr2 = str2.split('-').slice(1);
    const maxLength = Math.max(arr1.length, arr2.length);
    const differences = [];

    for (let i = 0; i < maxLength; i++) {
        if (arr1[i] !== arr2[i]) {
            differences.push({ index: i, value: arr1[i] });
        }
    }

    return differences;
}
